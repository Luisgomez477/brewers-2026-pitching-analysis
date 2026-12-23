from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

ROOT=Path(__file__).resolve().parents[1]
raw=ROOT/'data/raw/statcast_2026.csv'
if not raw.exists(): raise FileNotFoundError('Missing data/raw/statcast_2026.csv; run 01_download.py or place CSV there.')
df=pd.read_csv(raw, low_memory=False)
required=['game_date','game_type','game_year','home_team','away_team','inning_topbot','pitch_type','release_speed','balls','strikes','type','events','launch_speed','on_1b','on_2b','on_3b','pitcher']
missing=[x for x in required if x not in df.columns]
if missing: raise ValueError('Required Statcast columns missing: '+', '.join(missing))
raw_count=len(df)
df=df.loc[(pd.to_numeric(df.game_year,errors='coerce')==2026)&(df.game_type=='R')].copy()
season_count=len(df)
half=df.inning_topbot.astype(str).str.lower()
throwing=np.where(half.eq('top'),df.home_team,np.where(half.eq('bot'),df.away_team,None))
df=df.loc[throwing=='MIL'].copy()
team_count=len(df)
if df.empty: raise RuntimeError('No MIL pitching rows after filtering season, game type and inning half. Verify team filter / raw data.')
if 'game_pk' in df and 'at_bat_number' in df and 'pitch_number' in df:
    keys=['game_pk','at_bat_number','pitch_number']
    dup=int(df.duplicated(keys).sum())
else: dup=None
df['runners_on']=df[['on_1b','on_2b','on_3b']].notna().any(axis=1).astype(int)
df['count']=df.balls.astype(str)+'-'+df.strikes.astype(str)
df['is_bip']=(df.type=='X').astype(int)
hit_events={'single','double','triple','home_run'}
df['hit']=df.events.isin(hit_events).astype(int)
df['home_run']=(df.events=='home_run').astype(int)
for c in ['release_speed','launch_speed','balls','strikes','plate_x','plate_z']:
    if c in df: df[c]=pd.to_numeric(df[c],errors='coerce')
# Only model outcomes on batted-ball pitches with measured launch speed.
bip=df.loc[(df.is_bip==1)&df.launch_speed.notna()].copy()
if bip.empty: raise RuntimeError('No batted-ball rows with measured launch_speed; inspect data before progressing.')
for d in ['data/processed','output/tables','output/figures']:(ROOT/d).mkdir(parents=True,exist_ok=True)
df.to_csv(ROOT/'data/processed/pitches.csv',index=False)
bip.to_csv(ROOT/'data/processed/contact.csv',index=False)

def save_table(name, table):
    table.to_csv(ROOT/'output/tables'/f'{name}.csv',index=False)

def summary(group, name):
    g=bip.groupby(group,dropna=False).agg(n=('hit','size'),hits=('hit','sum'),hr=('home_run','sum'),exit_mean=('launch_speed','mean'),exit_median=('launch_speed','median')).reset_index()
    g['hit_rate_pct']=100*g.hits/g.n
    g['hr_rate_pct']=100*g.hr/g.n
    save_table(name,g)
    return g
mix=df.groupby('pitch_type',dropna=False).agg(n=('pitch_type','size'),velocity_mph=('release_speed','mean')).reset_index().sort_values('n',ascending=False)
mix['share_pct']=100*mix.n/len(df)
save_table('01_pitch_mix',mix)
by_pitcher=df.groupby(['pitcher','pitch_type'],dropna=False).agg(n=('pitch_type','size'),velocity_mph=('release_speed','mean')).reset_index()
by_pitcher['pitcher_total']=by_pitcher.groupby('pitcher').n.transform('sum')
by_pitcher['share_pct']=100*by_pitcher.n/by_pitcher.pitcher_total
save_table('02_pitcher_arsenal',by_pitcher)
contact_type=summary(['pitch_type'],'03_contact_by_pitch')
count=summary(['balls','strikes'],'04_contact_by_count')
base=summary(['runners_on'],'05_contact_by_runners')
combo=summary(['pitch_type','balls','strikes','runners_on'],'06_contact_by_situation')
# Count-aggregated data enable identical chart semantics in offline HTML.
monthly=df.assign(month=pd.to_datetime(df.game_date).dt.to_period('M').astype(str)).groupby(['month','pitch_type']).size().reset_index(name='n')
save_table('07_pitch_type_by_month',monthly)
numeric=['release_speed','launch_speed','balls','strikes','runners_on','hit','home_run']
corr=bip[numeric].corr()
corr.to_csv(ROOT/'output/tables/08_correlation.csv')

plt.rcParams.update({'figure.figsize':(9,5),'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
def figure(name):
    plt.tight_layout(); plt.savefig(ROOT/'output/figures'/f'{name}.png',dpi=180); plt.savefig(ROOT/'output/figures'/f'{name}.pdf');plt.close()
plt.bar(mix.pitch_type.fillna('unknown').astype(str),mix.share_pct,color='#0074C8');plt.ylabel('Share of pitches (%)');plt.xlabel('Pitch type');plt.title('Pitch selection by pitch type');figure('01_pitch_mix')
plt.bar(mix.pitch_type.fillna('unknown').astype(str),mix.velocity_mph,color='#003B70');plt.ylabel('Average release speed (mph)');plt.xlabel('Pitch type');plt.title('Average pitch velocity by type');figure('02_speed')
ct=contact_type.sort_values('n',ascending=False)
plt.bar(ct.pitch_type.fillna('unknown').astype(str),ct.exit_mean,color='#0074C8');plt.ylabel('Average exit velocity (mph)');plt.xlabel('Pitch type');plt.title('Measured contact speed by pitch type');figure('03_exit')
plt.bar(ct.pitch_type.fillna('unknown').astype(str),ct.hit_rate_pct,color='#003B70');plt.ylabel('Hits / measured BIP (%)');plt.xlabel('Pitch type');plt.title('Observed hit rate on measured contact');figure('04_hit')
labels=count.balls.astype(str)+'-'+count.strikes.astype(str)
plt.scatter(labels,count.exit_mean,s=np.maximum(count.n,1)*0.2,c=count.hit_rate_pct,cmap='viridis');plt.xlabel('Ball-strike count');plt.ylabel('Mean exit velocity (mph)');plt.title('Count, contact speed and hit rate (color), sample size (size)');plt.colorbar(label='Hit rate (%)');figure('05_count')
plt.imshow(corr.values,cmap='coolwarm',vmin=-1,vmax=1);plt.xticks(range(len(numeric)),numeric,rotation=50,ha='right');plt.yticks(range(len(numeric)),numeric)
for i in range(len(numeric)):
    for j in range(len(numeric)): plt.text(j,i,f'{corr.iloc[i,j]:.2f}',ha='center',va='center',fontsize=8)
plt.colorbar(label='Pearson correlation');plt.title('Contact-subset correlation');figure('06_correlations')
plt.boxplot([bip.loc[bip.runners_on==0,'launch_speed'],bip.loc[bip.runners_on==1,'launch_speed']],tick_labels=['Bases empty','Runners on']);plt.ylabel('Exit velocity (mph)');plt.title('Contact velocity by baserunner situation');figure('07_baserunners')

# Fit OLS on all complete rows (no split), using only features available by release.
model=bip.dropna(subset=['pitch_type','release_speed','balls','strikes','runners_on','launch_speed']).copy()
model=model[model.pitch_type.astype(str).str.len()>0]
if len(model)<30 or model.pitch_type.nunique()<2: raise RuntimeError('Too few complete model rows or pitch categories.')
formula='{} ~ release_speed + balls + strikes + runners_on + C(pitch_type)'
reg=smf.ols(formula.format('launch_speed'),data=model).fit()
lpm=smf.ols(formula.format('hit'),data=model).fit()
for name,fit in [('exit_velocity',reg),('hit_probability',lpm)]:
    x=fit.summary2().tables[1].rename_axis('term').reset_index()
    save_table('model_'+name,x)
    save_table('predictions_'+name,pd.DataFrame({'actual':model['launch_speed' if name=='exit_velocity' else 'hit'], 'predicted':fit.fittedvalues}))
plt.scatter(reg.fittedvalues,model.launch_speed,s=5,alpha=.2);lo=min(reg.fittedvalues.min(),model.launch_speed.min());hi=max(reg.fittedvalues.max(),model.launch_speed.max());plt.plot([lo,hi],[lo,hi],color='black');plt.xlabel('Predicted exit velocity (mph)');plt.ylabel('Actual exit velocity (mph)');plt.title('OLS fitted versus observed exit velocity');figure('08_regression_fit')
plt.scatter(reg.fittedvalues,reg.resid,s=5,alpha=.2);plt.axhline(0,color='black');plt.xlabel('Predicted exit velocity (mph)');plt.ylabel('Residual (mph)');plt.title('Regression residuals');figure('09_regression_residuals')
plt.hist([lpm.fittedvalues[model.hit==0],lpm.fittedvalues[model.hit==1]],bins=25,label=['Not hit','Hit'],alpha=.65);plt.legend();plt.xlabel('LPM predicted probability (not capped)');plt.ylabel('Measured BIP rows');plt.title('Predicted hit probability by observed result');figure('10_lpm')
pred=lpm.fittedvalues
pred_yes=(pred>=.5).astype(int)
confusion=pd.crosstab(model.hit,pred_yes,rownames=['actual_hit'],colnames=['predicted_hit']).reindex(index=[0,1],columns=[0,1],fill_value=0)
confusion.to_csv(ROOT/'output/tables/09_confusion.csv')
metrics=pd.DataFrame([{'model':'exit_velocity','rows':len(model),'r_squared':reg.rsquared,'rmse_mph':float(np.sqrt(np.mean(reg.resid**2)))}, {'model':'hit_linear_probability','rows':len(model),'r_squared':lpm.rsquared,'accuracy':float((pred_yes==model.hit).mean()),'majority_baseline_accuracy':float(model.hit.value_counts(normalize=True).max()),'out_of_range_n':int(((pred<0)|(pred>1)).sum()),'out_of_range_pct':float(100*((pred<0)|(pred>1)).mean()),'average_predicted':float(pred.mean()),'observed_hit_rate':float(model.hit.mean()),'min_predicted':float(pred.min()),'max_predicted':float(pred.max())}])
save_table('10_model_metrics',metrics)
# 3 empirical scenarios attach predictions from both models, no extrapolated invented values.
scenarios=model[['pitch_type','release_speed','balls','strikes','runners_on']].drop_duplicates().iloc[[0,len(model.drop_duplicates(subset=['pitch_type','release_speed','balls','strikes','runners_on']))//2,-1]].copy()
scenarios['predicted_exit_mph']=reg.predict(scenarios).values
scenarios['predicted_hit_probability']=lpm.predict(scenarios).values
save_table('11_scenarios',scenarios)
with (ROOT/'documentation/data_audit.md').open('w',encoding='utf-8') as f:
    f.write(f'# Data audit (automatically generated)\n\nRaw: {raw_count} rows; 2026 R: {season_count}; MIL pitching: {team_count}; measured BIP: {len(bip)}; model complete cases: {len(model)}.\n\n')
    f.write(f'Duplicated pitch keys: {dup}; columns: {len(df.columns)}.\n\n')
    f.write('Pitcher in output file is MLB player ID; personal names are not exported to the HTML.\n\n')
    f.write('Event outcomes might lack final results for all BIP events; inspect this before articles or recommendations.\n\n')
    f.write('## Missingness / types\n\n| Column | dtype | Missing % | distinct |\n|---|---|---:|---:|\n')
    for col in df.columns:
        f.write(f'| {col} | {df[col].dtype} | {100*df[col].isna().mean():.1f} | {df[col].nunique(dropna=True)} |\n')
with (ROOT/'documentation/codebook.md').open('w',encoding='utf-8') as f:
    f.write('# Codebook (review every term against official CSV docs)\n\n')
    f.write('https://baseballsavant.mlb.com/csv-docs\n\n')
    f.write('| Column | Type | Missing % | Meaning / transformations |\n|---|---|---:|---|\n')
    meanings={'runners_on':'1 if at least one on-base ID was present before pitch','count':'balls and strikes before pitch','is_bip':'1 if type == X (in play)','hit':'1 for events single/double/triple/home_run','home_run':'1 for events home_run'}
    for c in df.columns:
        f.write(f'| {c} | {df[c].dtype} | {100*df[c].isna().mean():.1f} | {meanings.get(c,"See official Statcast CSV documentation; review definition")} |\n')
print('Analyzed',len(df),'Brewers pitching rows;',len(bip),'BIP with launch_speed;',len(model),'model rows')
print(metrics.to_string(index=False))
