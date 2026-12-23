# Data audit (automatically generated)

Raw: 27153 rows; 2026 R: 23719; MIL pitching: 23719; measured BIP: 3840; model complete cases: 3836.

Duplicated pitch keys: 0; columns: 124.

Pitcher in output file is MLB player ID; personal names are not exported to the HTML.

Event outcomes might lack final results for all BIP events; inspect this before articles or recommendations.

## Missingness / types

| Column | dtype | Missing % | distinct |
|---|---|---:|---:|
| pitch_type | object | 0.4 | 13 |
| game_date | object | 0.0 | 159 |
| release_speed | float64 | 0.4 | 413 |
| release_pos_x | float64 | 0.4 | 690 |
| release_pos_z | float64 | 0.4 | 353 |
| player_name | object | 0.0 | 34 |
| batter | int64 | 0.0 | 420 |
| pitcher | int64 | 0.0 | 34 |
| events | object | 74.7 | 20 |
| description | object | 0.0 | 14 |
| spin_dir | float64 | 100.0 | 0 |
| spin_rate_deprecated | float64 | 100.0 | 0 |
| break_angle_deprecated | float64 | 100.0 | 0 |
| break_length_deprecated | float64 | 100.0 | 0 |
| zone | float64 | 0.4 | 13 |
| des | object | 74.7 | 4749 |
| game_type | object | 0.0 | 1 |
| stand | object | 0.0 | 2 |
| p_throws | object | 0.0 | 2 |
| home_team | object | 0.0 | 23 |
| away_team | object | 0.0 | 23 |
| type | object | 0.0 | 3 |
| hit_location | float64 | 78.0 | 9 |
| bb_type | object | 83.7 | 4 |
| balls | int64 | 0.0 | 4 |
| strikes | int64 | 0.0 | 3 |
| game_year | int64 | 0.0 | 1 |
| pfx_x | float64 | 0.4 | 389 |
| pfx_z | float64 | 0.4 | 364 |
| plate_x | float64 | 0.4 | 23619 |
| plate_z | float64 | 0.4 | 23619 |
| on_3b | float64 | 91.9 | 230 |
| on_2b | float64 | 83.3 | 299 |
| on_1b | float64 | 70.1 | 363 |
| outs_when_up | int64 | 0.0 | 3 |
| inning | int64 | 0.0 | 12 |
| inning_topbot | object | 0.0 | 2 |
| hc_x | float64 | 83.7 | 2747 |
| hc_y | float64 | 83.7 | 2658 |
| tfs_deprecated | float64 | 100.0 | 0 |
| tfs_zulu_deprecated | float64 | 100.0 | 0 |
| umpire | float64 | 100.0 | 0 |
| sv_id | float64 | 100.0 | 0 |
| vx0 | float64 | 0.4 | 23619 |
| vy0 | float64 | 0.4 | 23619 |
| vz0 | float64 | 0.4 | 23619 |
| ax | float64 | 0.4 | 23619 |
| ay | float64 | 0.4 | 23619 |
| az | float64 | 0.4 | 23619 |
| sz_top | float64 | 0.4 | 252 |
| sz_bot | float64 | 0.4 | 183 |
| hit_distance_sc | float64 | 67.9 | 437 |
| launch_speed | float64 | 67.9 | 768 |
| launch_angle | float64 | 67.8 | 176 |
| effective_speed | float64 | 0.5 | 453 |
| release_spin_rate | float64 | 1.0 | 1912 |
| release_extension | float64 | 0.4 | 51 |
| game_pk | int64 | 0.0 | 162 |
| fielder_2 | int64 | 0.0 | 4 |
| fielder_3 | int64 | 0.0 | 8 |
| fielder_4 | int64 | 0.0 | 8 |
| fielder_5 | int64 | 0.0 | 5 |
| fielder_6 | int64 | 0.0 | 4 |
| fielder_7 | int64 | 0.0 | 10 |
| fielder_8 | int64 | 0.0 | 6 |
| fielder_9 | int64 | 0.0 | 8 |
| release_pos_y | float64 | 0.4 | 374 |
| estimated_ba_using_speedangle | float64 | 84.0 | 539 |
| estimated_woba_using_speedangle | float64 | 75.0 | 847 |
| woba_value | float64 | 74.7 | 8 |
| woba_denom | float64 | 74.9 | 2 |
| babip_value | float64 | 74.7 | 2 |
| iso_value | float64 | 74.7 | 4 |
| launch_speed_angle | float64 | 83.8 | 6 |
| at_bat_number | int64 | 0.0 | 109 |
| pitch_number | int64 | 0.0 | 12 |
| pitch_name | object | 0.4 | 13 |
| home_score | int64 | 0.0 | 20 |
| away_score | int64 | 0.0 | 15 |
| bat_score | int64 | 0.0 | 18 |
| fld_score | int64 | 0.0 | 20 |
| post_away_score | int64 | 0.0 | 15 |
| post_home_score | int64 | 0.0 | 20 |
| post_bat_score | int64 | 0.0 | 18 |
| post_fld_score | int64 | 0.0 | 20 |
| if_fielding_alignment | object | 1.0 | 3 |
| of_fielding_alignment | object | 1.0 | 2 |
| spin_axis | float64 | 1.0 | 357 |
| delta_home_win_exp | float64 | 0.0 | 385 |
| delta_run_exp | float64 | 0.3 | 1166 |
| bat_speed | float64 | 54.2 | 639 |
| swing_length | float64 | 54.2 | 91 |
| miss_distance | float64 | 88.5 | 2588 |
| estimated_slg_using_speedangle | float64 | 84.0 | 985 |
| delta_pitcher_run_exp | float64 | 0.3 | 1166 |
| hyper_speed | float64 | 67.6 | 261 |
| home_score_diff | int64 | 0.0 | 29 |
| bat_score_diff | int64 | 0.0 | 32 |
| home_win_exp | float64 | 0.0 | 1000 |
| bat_win_exp | float64 | 0.0 | 999 |
| age_pit_legacy | int64 | 0.0 | 9 |
| age_bat_legacy | int64 | 0.0 | 19 |
| age_pit | int64 | 0.0 | 11 |
| age_bat | int64 | 0.0 | 19 |
| n_thruorder_pitcher | int64 | 0.0 | 4 |
| n_priorpa_thisgame_player_at_bat | int64 | 0.0 | 7 |
| pitcher_days_since_prev_game | float64 | 4.3 | 34 |
| batter_days_since_prev_game | float64 | 1.1 | 20 |
| pitcher_days_until_next_game | float64 | 2.6 | 37 |
| batter_days_until_next_game | float64 | 1.4 | 19 |
| api_break_z_with_gravity | float64 | 0.4 | 594 |
| api_break_x_arm | float64 | 0.4 | 390 |
| api_break_x_batter_in | float64 | 0.4 | 392 |
| arm_angle | float64 | 1.1 | 731 |
| attack_angle | float64 | 54.2 | 10860 |
| attack_direction | float64 | 54.2 | 10860 |
| swing_path_tilt | float64 | 54.2 | 10860 |
| intercept_ball_minus_batter_pos_x_inches | float64 | 54.3 | 10846 |
| intercept_ball_minus_batter_pos_y_inches | float64 | 54.3 | 10846 |
| runners_on | int64 | 0.0 | 2 |
| count | object | 0.0 | 12 |
| is_bip | int64 | 0.0 | 2 |
| hit | int64 | 0.0 | 2 |
| home_run | int64 | 0.0 | 2 |
