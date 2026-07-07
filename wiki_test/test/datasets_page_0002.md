[
  {
    "dataset_id": "300210",
    "ds_schema": "ba",
    "set_name": "离线数据集合集二级指标项目概览",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, country, region, indicator_map['carden_caton_cnt'] as carden_caton_cnt, indicator_map['carden_battle_cnt'] as carden_battle_cnt, indicator_map['memory_pss'] as memory_pss, indicator_map['memory_battle_cnt'] as memory_battle_cnt, indicator_map['elec_ma'] as elec_ma, indicator_map['elec_battle_cnt'] as elec_battle_cnt, indicator_map['network_stdping_cnt'] as network_stdping_cnt, indicator_map['network_battle_cnt'] as network_battle_cnt, indicator_map['smallreconnect_per10min_cnt'] as smallreconnect_per10min_cnt, indicator_map['smallreconnect_per10min_battle_cnt'] as smallreconnect_per10min_battle_cnt, indicator_map['login_sucess_cnt'] as login_sucess_cnt, indicator_map['login_auth_cnt'] as login_auth_cnt, indicator_map['match_success_cnt'] as match_success_cnt, indicator_map['match_battle_cnt'] as match_battle_cnt, indicator_map['rendering_fill_total'] as rendering_fill_total, indicator_map['rendering_battle_cnt'] as rendering_battle_cnt, indicator_map['avgfps_unity'] as avgfps_unity, indicator_map['avgfps_unity_battle_cnt'] as avgfps_unity_battle_cnt, indicator_map['network_timedelay_cnt'] as network_timedelay_cnt, indicator_map['match_success_time'] as match_success_time from mt_ads_pre.ads_gamebi_roger_secondary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}",
    "wide_table": "mt_ads_pre.ads_gamebi_roger_secondary_di",
    "fact_tables": [
      "mt_ads_pre.ads_gamebi_roger_secondary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_pre.ads_gamebi_roger_secondary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300211",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增纯净留存、ltv",
    "set_type": "sql",
    "set_sql": "SELECT country, region, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300212",
    "ds_schema": "ba",
    "set_name": "实时概览新增次留、7留",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, register_charge_amt[2] as register_charge_amt_2, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, register_charge_amt[7] as register_charge_amt_7, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, register_charge_amt[30] as register_charge_amt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300213",
    "ds_schema": "ba",
    "set_name": "实时概览指标卡-新增留存zgame",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d FROM mt_ads_realtime_pre.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} AND point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) GROUP BY logymd, region, country",
    "wide_table": "mt_ads_realtime_pre.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300214",
    "ds_schema": "ba",
    "set_name": "实时趋势图——新增留存new",
    "set_type": "sql",
    "set_sql": "SELECT logymd, country, region, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d, point FROM mt_ads_realtime_pre.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}",
    "wide_table": "mt_ads_realtime_pre.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300215",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——新增留存new",
    "set_type": "sql",
    "set_sql": "select country, region, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d from( select granularity_type, date_type, appname, logymd, point, country, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d from mt_ads_realtime_pre.realtime_create_role_retention) a left outer join ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime_pre.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300216",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存new",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} ",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300217",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存ltv",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[30] as register_charge_amt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "user_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300218",
    "ds_schema": "ba",
    "set_name": "离线数据集-分区表-新增留存ltv",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[30] as register_charge_amt_30 from mt_ads.ads_decismart_reten_ltv_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} ",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_di",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300219",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合-没有剔除刷号",
    "set_type": "sql",
    "set_sql": "select date_range as logymd ${pushdown_dims_exclude_logymd}, sum(active_cnt) / substr(logymd, 9, 2) as active_cnt_month, sum(active_cnt_period) as active_cnt_period, sum(pay_cnt_period) as pay_cnt_period, sum(active_cnt_90days) as active_cnt_90days, sum(vaild_user_cnt) as vaild_user_cnt, sum(vaild_user_online_dur) as vaild_user_online_dur, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(online_dur) as online_dur, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_cnt_total) as register_cnt_total, sum(pay_amt_exrate) as pay_amt_exrate, sum(actual_pay_amt) as actual_pay_amt, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads_pre.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and user_type = 1 and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by date_range,logymd ${pushdown_dims_exclude_logymd}",
    "wide_table": "mt_ads_pre.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads_pre.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_pre.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "pushdown_dims_exclude_logymd",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims_exclude_logymd"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300220",
    "ds_schema": "ba",
    "set_name": "离线数据集游廊下钻",
    "set_type": "sql",
    "set_sql": "select logymd, a.arcade_label as arcade_label, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and arcade_label is not null and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${arcade_label} group by logymd, arcade_label",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "arcade_label"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "arcade_label"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300221",
    "ds_schema": "ba",
    "set_name": "离线数据集支付渠道",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, a.pay_channel as pay_channel, sum(pay_amt) as pay_amt from mt_ads.ads_decismart_pay_channel_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and pay_channel is not null and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${arcade_label} group by date_range, pay_channel",
    "wide_table": "mt_ads.ads_decismart_pay_channel_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_channel_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_pay_channel_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "arcade_label"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "arcade_label"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300222",
    "ds_schema": "ba",
    "set_name": "离线数据集-留存1-180每天210/240/270/300/330/360",
    "set_type": "sql",
    "set_sql": "select logymd, register_reten_cnt[1] as register_reten_cnt_1, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, register_reten_cnt[2] as register_reten_cnt_2, if(register_reten_cnt[3] is null, 0, register_reten_cnt[1]) as register_reten_cnt_3_total, register_reten_cnt[3] as register_reten_cnt_3, if(register_reten_cnt[4] is null, 0, register_reten_cnt[1]) as register_reten_cnt_4_total, register_reten_cnt[4] as register_reten_cnt_4, if(register_reten_cnt[5] is null, 0, register_reten_cnt[1]) as register_reten_cnt_5_total, register_reten_cnt[5] as register_reten_cnt_5, if(register_reten_cnt[6] is null, 0, register_reten_cnt[1]) as register_reten_cnt_6_total, register_reten_cnt[6] as register_reten_cnt_6, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, register_reten_cnt[7] as register_reten_cnt_7, if(register_reten_cnt[8] is null, 0, register_reten_cnt[1]) as register_reten_cnt_8_total, register_reten_cnt[8] as register_reten_cnt_8, if(register_reten_cnt[9] is null, 0, register_reten_cnt[1]) as register_reten_cnt_9_total, register_reten_cnt[9] as register_reten_cnt_9, if(register_reten_cnt[10] is null, 0, register_reten_cnt[1]) as register_reten_cnt_10_total, register_reten_cnt[10] as register_reten_cnt_10, if(register_reten_cnt[11] is null, 0, register_reten_cnt[1]) as register_reten_cnt_11_total, register_reten_cnt[11] as register_reten_cnt_11, if(register_reten_cnt[12] is null, 0, register_reten_cnt[1]) as register_reten_cnt_12_total, register_reten_cnt[12] as register_reten_cnt_12, if(register_reten_cnt[13] is null, 0, register_reten_cnt[1]) as register_reten_cnt_13_total, register_reten_cnt[13] as register_reten_cnt_13, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, register_reten_cnt[14] as register_reten_cnt_14, if(register_reten_cnt[15] is null, 0, register_reten_cnt[1]) as register_reten_cnt_15_total, register_reten_cnt[15] as register_reten_cnt_15, if(register_reten_cnt[16] is null, 0, register_reten_cnt[1]) as register_reten_cnt_16_total, register_reten_cnt[16] as register_reten_cnt_16, if(register_reten_cnt[17] is null, 0, register_reten_cnt[1]) as register_reten_cnt_17_total, register_reten_cnt[17] as register_reten_cnt_17, if(register_reten_cnt[18] is null, 0, register_reten_cnt[1]) as register_reten_cnt_18_total, register_reten_cnt[18] as register_reten_cnt_18, if(register_reten_cnt[19] is null, 0, register_reten_cnt[1]) as register_reten_cnt_19_total, register_reten_cnt[19] as register_reten_cnt_19, if(register_reten_cnt[20] is null, 0, register_reten_cnt[1]) as register_reten_cnt_20_total, register_reten_cnt[20] as register_reten_cnt_20, if(register_reten_cnt[21] is null, 0, register_reten_cnt[1]) as register_reten_cnt_21_total, register_reten_cnt[21] as register_reten_cnt_21, if(register_reten_cnt[22] is null, 0, register_reten_cnt[1]) as register_reten_cnt_22_total, register_reten_cnt[22] as register_reten_cnt_22, if(register_reten_cnt[23] is null, 0, register_reten_cnt[1]) as register_reten_cnt_23_total, register_reten_cnt[23] as register_reten_cnt_23, if(register_reten_cnt[24] is null, 0, register_reten_cnt[1]) as register_reten_cnt_24_total, register_reten_cnt[24] as register_reten_cnt_24, if(register_reten_cnt[25] is null, 0, register_reten_cnt[1]) as register_reten_cnt_25_total, register_reten_cnt[25] as register_reten_cnt_25, if(register_reten_cnt[26] is null, 0, register_reten_cnt[1]) as register_reten_cnt_26_total, register_reten_cnt[26] as register_reten_cnt_26, if(register_reten_cnt[27] is null, 0, register_reten_cnt[1]) as register_reten_cnt_27_total, register_reten_cnt[27] as register_reten_cnt_27, if(register_reten_cnt[28] is null, 0, register_reten_cnt[1]) as register_reten_cnt_28_total, register_reten_cnt[28] as register_reten_cnt_28, if(register_reten_cnt[29] is null, 0, register_reten_cnt[1]) as register_reten_cnt_29_total, register_reten_cnt[29] as register_reten_cnt_29, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[30] as register_reten_cnt_30, if(register_reten_cnt[31] is null, 0, register_reten_cnt[1]) as register_reten_cnt_31_total, register_reten_cnt[31] as register_reten_cnt_31, if(register_reten_cnt[32] is null, 0, register_reten_cnt[1]) as register_reten_cnt_32_total, register_reten_cnt[32] as register_reten_cnt_32, if(register_reten_cnt[33] is null, 0, register_reten_cnt[1]) as register_reten_cnt_33_total, register_reten_cnt[33] as register_reten_cnt_33, if(register_reten_cnt[34] is null, 0, register_reten_cnt[1]) as register_reten_cnt_34_total, register_reten_cnt[34] as register_reten_cnt_34, if(register_reten_cnt[35] is null, 0, register_reten_cnt[1]) as register_reten_cnt_35_total, register_reten_cnt[35] as register_reten_cnt_35, if(register_reten_cnt[36] is null, 0, register_reten_cnt[1]) as register_reten_cnt_36_total, register_reten_cnt[36] as register_reten_cnt_36, if(register_reten_cnt[37] is null, 0, register_reten_cnt[1]) as register_reten_cnt_37_total, register_reten_cnt[37] as register_reten_cnt_37, if(register_reten_cnt[38] is null, 0, register_reten_cnt[1]) as register_reten_cnt_38_total, register_reten_cnt[38] as register_reten_cnt_38, if(register_reten_cnt[39] is null, 0, register_reten_cnt[1]) as register_reten_cnt_39_total, register_reten_cnt[39] as register_reten_cnt_39, if(register_reten_cnt[40] is null, 0, register_reten_cnt[1]) as register_reten_cnt_40_total, register_reten_cnt[40] as register_reten_cnt_40, if(register_reten_cnt[41] is null, 0, register_reten_cnt[1]) as register_reten_cnt_41_total, register_reten_cnt[41] as register_reten_cnt_41, if(register_reten_cnt[42] is null, 0, register_reten_cnt[1]) as register_reten_cnt_42_total, register_reten_cnt[42] as register_reten_cnt_42, if(register_reten_cnt[43] is null, 0, register_reten_cnt[1]) as register_reten_cnt_43_total, register_reten_cnt[43] as register_reten_cnt_43, if(register_reten_cnt[44] is null, 0, register_reten_cnt[1]) as register_reten_cnt_44_total, register_reten_cnt[44] as register_reten_cnt_44, if(register_reten_cnt[45] is null, 0, register_reten_cnt[1]) as register_reten_cnt_45_total, register_reten_cnt[45] as register_reten_cnt_45, if(register_reten_cnt[46] is null, 0, register_reten_cnt[1]) as register_reten_cnt_46_total, register_reten_cnt[46] as register_reten_cnt_46, if(register_reten_cnt[47] is null, 0, register_reten_cnt[1]) as register_reten_cnt_47_total, register_reten_cnt[47] as register_reten_cnt_47, if(register_reten_cnt[48] is null, 0, register_reten_cnt[1]) as register_reten_cnt_48_total, register_reten_cnt[48] as register_reten_cnt_48, if(register_reten_cnt[49] is null, 0, register_reten_cnt[1]) as register_reten_cnt_49_total, register_reten_cnt[49] as register_reten_cnt_49, if(register_reten_cnt[50] is null, 0, register_reten_cnt[1]) as register_reten_cnt_50_total, register_reten_cnt[50] as register_reten_cnt_50, if(register_reten_cnt[51] is null, 0, register_reten_cnt[1]) as register_reten_cnt_51_total, register_reten_cnt[51] as register_reten_cnt_51, if(register_reten_cnt[52] is null, 0, register_reten_cnt[1]) as register_reten_cnt_52_total, register_reten_cnt[52] as register_reten_cnt_52, if(register_reten_cnt[53] is null, 0, register_reten_cnt[1]) as register_reten_cnt_53_total, register_reten_cnt[53] as register_reten_cnt_53, if(register_reten_cnt[54] is null, 0, register_reten_cnt[1]) as register_reten_cnt_54_total, register_reten_cnt[54] as register_reten_cnt_54, if(register_reten_cnt[55] is null, 0, register_reten_cnt[1]) as register_reten_cnt_55_total, register_reten_cnt[55] as register_reten_cnt_55, if(register_reten_cnt[56] is null, 0, register_reten_cnt[1]) as register_reten_cnt_56_total, register_reten_cnt[56] as register_reten_cnt_56, if(register_reten_cnt[57] is null, 0, register_reten_cnt[1]) as register_reten_cnt_57_total, register_reten_cnt[57] as register_reten_cnt_57, if(register_reten_cnt[58] is null, 0, register_reten_cnt[1]) as register_reten_cnt_58_total, register_reten_cnt[58] as register_reten_cnt_58, if(register_reten_cnt[59] is null, 0, register_reten_cnt[1]) as register_reten_cnt_59_total, register_reten_cnt[59] as register_reten_cnt_59, if(register_reten_cnt[60] is null, 0, register_reten_cnt[1]) as register_reten_cnt_60_total, register_reten_cnt[60] as register_reten_cnt_60, if(register_reten_cnt[61] is null, 0, register_reten_cnt[1]) as register_reten_cnt_61_total, register_reten_cnt[61] as register_reten_cnt_61, if(register_reten_cnt[62] is null, 0, register_reten_cnt[1]) as register_reten_cnt_62_total, register_reten_cnt[62] as register_reten_cnt_62, if(register_reten_cnt[63] is null, 0, register_reten_cnt[1]) as register_reten_cnt_63_total, register_reten_cnt[63] as register_reten_cnt_63, if(register_reten_cnt[64] is null, 0, register_reten_cnt[1]) as register_reten_cnt_64_total, register_reten_cnt[64] as register_reten_cnt_64, if(register_reten_cnt[65] is null, 0, register_reten_cnt[1]) as register_reten_cnt_65_total, register_reten_cnt[65] as register_reten_cnt_65, if(register_reten_cnt[66] is null, 0, register_reten_cnt[1]) as register_reten_cnt_66_total, register_reten_cnt[66] as register_reten_cnt_66, if(register_reten_cnt[67] is null, 0, register_reten_cnt[1]) as register_reten_cnt_67_total, register_reten_cnt[67] as register_reten_cnt_67, if(register_reten_cnt[68] is null, 0, register_reten_cnt[1]) as register_reten_cnt_68_total, register_reten_cnt[68] as register_reten_cnt_68, if(register_reten_cnt[69] is null, 0, register_reten_cnt[1]) as register_reten_cnt_69_total, register_reten_cnt[69] as register_reten_cnt_69, if(register_reten_cnt[70] is null, 0, register_reten_cnt[1]) as register_reten_cnt_70_total, register_reten_cnt[70] as register_reten_cnt_70, if(register_reten_cnt[71] is null, 0, register_reten_cnt[1]) as register_reten_cnt_71_total, register_reten_cnt[71] as register_reten_cnt_71, if(register_reten_cnt[72] is null, 0, register_reten_cnt[1]) as register_reten_cnt_72_total, register_reten_cnt[72] as register_reten_cnt_72, if(register_reten_cnt[73] is null, 0, register_reten_cnt[1]) as register_reten_cnt_73_total, register_reten_cnt[73] as register_reten_cnt_73, if(register_reten_cnt[74] is null, 0, register_reten_cnt[1]) as register_reten_cnt_74_total, register_reten_cnt[74] as register_reten_cnt_74, if(register_reten_cnt[75] is null, 0, register_reten_cnt[1]) as register_reten_cnt_75_total, register_reten_cnt[75] as register_reten_cnt_75, if(register_reten_cnt[76] is null, 0, register_reten_cnt[1]) as register_reten_cnt_76_total, register_reten_cnt[76] as register_reten_cnt_76, if(register_reten_cnt[77] is null, 0, register_reten_cnt[1]) as register_reten_cnt_77_total, register_reten_cnt[77] as register_reten_cnt_77, if(register_reten_cnt[78] is null, 0, register_reten_cnt[1]) as register_reten_cnt_78_total, register_reten_cnt[78] as register_reten_cnt_78, if(register_reten_cnt[79] is null, 0, register_reten_cnt[1]) as register_reten_cnt_79_total, register_reten_cnt[79] as register_reten_cnt_79, if(register_reten_cnt[80] is null, 0, register_reten_cnt[1]) as register_reten_cnt_80_total, register_reten_cnt[80] as register_reten_cnt_80, if(register_reten_cnt[81] is null, 0, register_reten_cnt[1]) as register_reten_cnt_81_total, register_reten_cnt[81] as register_reten_cnt_81, if(register_reten_cnt[82] is null, 0, register_reten_cnt[1]) as register_reten_cnt_82_total, register_reten_cnt[82] as register_reten_cnt_82, if(register_reten_cnt[83] is null, 0, register_reten_cnt[1]) as register_reten_cnt_83_total, register_reten_cnt[83] as register_reten_cnt_83, if(register_reten_cnt[84] is null, 0, register_reten_cnt[1]) as register_reten_cnt_84_total, register_reten_cnt[84] as register_reten_cnt_84, if(register_reten_cnt[85] is null, 0, register_reten_cnt[1]) as register_reten_cnt_85_total, register_reten_cnt[85] as register_reten_cnt_85, if(register_reten_cnt[86] is null, 0, register_reten_cnt[1]) as register_reten_cnt_86_total, register_reten_cnt[86] as register_reten_cnt_86, if(register_reten_cnt[87] is null, 0, register_reten_cnt[1]) as register_reten_cnt_87_total, register_reten_cnt[87] as register_reten_cnt_87, if(register_reten_cnt[88] is null, 0, register_reten_cnt[1]) as register_reten_cnt_88_total, register_reten_cnt[88] as register_reten_cnt_88, if(register_reten_cnt[89] is null, 0, register_reten_cnt[1]) as register_reten_cnt_89_total, register_reten_cnt[89] as register_reten_cnt_89, if(register_reten_cnt[90] is null, 0, register_reten_cnt[1]) as register_reten_cnt_90_total, register_reten_cnt[90] as register_reten_cnt_90, if(register_reten_cnt[91] is null, 0, register_reten_cnt[1]) as register_reten_cnt_91_total, register_reten_cnt[91] as register_reten_cnt_91, if(register_reten_cnt[92] is null, 0, register_reten_cnt[1]) as register_reten_cnt_92_total, register_reten_cnt[92] as register_reten_cnt_92, if(register_reten_cnt[93] is null, 0, register_reten_cnt[1]) as register_reten_cnt_93_total, register_reten_cnt[93] as register_reten_cnt_93, if(register_reten_cnt[94] is null, 0, register_reten_cnt[1]) as register_reten_cnt_94_total, register_reten_cnt[94] as register_reten_cnt_94, if(register_reten_cnt[95] is null, 0, register_reten_cnt[1]) as register_reten_cnt_95_total, register_reten_cnt[95] as register_reten_cnt_95, if(register_reten_cnt[96] is null, 0, register_reten_cnt[1]) as register_reten_cnt_96_total, register_reten_cnt[96] as register_reten_cnt_96, if(register_reten_cnt[97] is null, 0, register_reten_cnt[1]) as register_reten_cnt_97_total, register_reten_cnt[97] as register_reten_cnt_97, if(register_reten_cnt[98] is null, 0, register_reten_cnt[1]) as register_reten_cnt_98_total, register_reten_cnt[98] as register_reten_cnt_98, if(register_reten_cnt[99] is null, 0, register_reten_cnt[1]) as register_reten_cnt_99_total, register_reten_cnt[99] as register_reten_cnt_99, if(register_reten_cnt[100] is null, 0, register_reten_cnt[1]) as register_reten_cnt_100_total, register_reten_cnt[100] as register_reten_cnt_100, if(register_reten_cnt[101] is null, 0, register_reten_cnt[1]) as register_reten_cnt_101_total, register_reten_cnt[101] as register_reten_cnt_101, if(register_reten_cnt[102] is null, 0, register_reten_cnt[1]) as register_reten_cnt_102_total, register_reten_cnt[102] as register_reten_cnt_102, if(register_reten_cnt[103] is null, 0, register_reten_cnt[1]) as register_reten_cnt_103_total, register_reten_cnt[103] as register_reten_cnt_103, if(register_reten_cnt[104] is null, 0, register_reten_cnt[1]) as register_reten_cnt_104_total, register_reten_cnt[104] as register_reten_cnt_104, if(register_reten_cnt[105] is null, 0, register_reten_cnt[1]) as register_reten_cnt_105_total, register_reten_cnt[105] as register_reten_cnt_105, if(register_reten_cnt[106] is null, 0, register_reten_cnt[1]) as register_reten_cnt_106_total, register_reten_cnt[106] as register_reten_cnt_106, if(register_reten_cnt[107] is null, 0, register_reten_cnt[1]) as register_reten_cnt_107_total, register_reten_cnt[107] as register_reten_cnt_107, if(register_reten_cnt[108] is null, 0, register_reten_cnt[1]) as register_reten_cnt_108_total, register_reten_cnt[108] as register_reten_cnt_108, if(register_reten_cnt[109] is null, 0, register_reten_cnt[1]) as register_reten_cnt_109_total, register_reten_cnt[109] as register_reten_cnt_109, if(register_reten_cnt[110] is null, 0, register_reten_cnt[1]) as register_reten_cnt_110_total, register_reten_cnt[110] as register_reten_cnt_110, if(register_reten_cnt[111] is null, 0, register_reten_cnt[1]) as register_reten_cnt_111_total, register_reten_cnt[111] as register_reten_cnt_111, if(register_reten_cnt[112] is null, 0, register_reten_cnt[1]) as register_reten_cnt_112_total, register_reten_cnt[112] as register_reten_cnt_112, if(register_reten_cnt[113] is null, 0, register_reten_cnt[1]) as register_reten_cnt_113_total, register_reten_cnt[113] as register_reten_cnt_113, if(register_reten_cnt[114] is null, 0, register_reten_cnt[1]) as register_reten_cnt_114_total, register_reten_cnt[114] as register_reten_cnt_114, if(register_reten_cnt[115] is null, 0, register_reten_cnt[1]) as register_reten_cnt_115_total, register_reten_cnt[115] as register_reten_cnt_115, if(register_reten_cnt[116] is null, 0, register_reten_cnt[1]) as register_reten_cnt_116_total, register_reten_cnt[116] as register_reten_cnt_116, if(register_reten_cnt[117] is null, 0, register_reten_cnt[1]) as register_reten_cnt_117_total, register_reten_cnt[117] as register_reten_cnt_117, if(register_reten_cnt[118] is null, 0, register_reten_cnt[1]) as register_reten_cnt_118_total, register_reten_cnt[118] as register_reten_cnt_118, if(register_reten_cnt[119] is null, 0, register_reten_cnt[1]) as register_reten_cnt_119_total, register_reten_cnt[119] as register_reten_cnt_119, if(register_reten_cnt[120] is null, 0, register_reten_cnt[1]) as register_reten_cnt_120_total, register_reten_cnt[120] as register_reten_cnt_120, if(register_reten_cnt[121] is null, 0, register_reten_cnt[1]) as register_reten_cnt_121_total, register_reten_cnt[121] as register_reten_cnt_121, if(register_reten_cnt[122] is null, 0, register_reten_cnt[1]) as register_reten_cnt_122_total, register_reten_cnt[122] as register_reten_cnt_122, if(register_reten_cnt[123] is null, 0, register_reten_cnt[1]) as register_reten_cnt_123_total, register_reten_cnt[123] as register_reten_cnt_123, if(register_reten_cnt[124] is null, 0, register_reten_cnt[1]) as register_reten_cnt_124_total, register_reten_cnt[124] as register_reten_cnt_124, if(register_reten_cnt[125] is null, 0, register_reten_cnt[1]) as register_reten_cnt_125_total, register_reten_cnt[125] as register_reten_cnt_125, if(register_reten_cnt[126] is null, 0, register_reten_cnt[1]) as register_reten_cnt_126_total, register_reten_cnt[126] as register_reten_cnt_126, if(register_reten_cnt[127] is null, 0, register_reten_cnt[1]) as register_reten_cnt_127_total, register_reten_cnt[127] as register_reten_cnt_127, if(register_reten_cnt[128] is null, 0, register_reten_cnt[1]) as register_reten_cnt_128_total, register_reten_cnt[128] as register_reten_cnt_128, if(register_reten_cnt[129] is null, 0, register_reten_cnt[1]) as register_reten_cnt_129_total, register_reten_cnt[129] as register_reten_cnt_129, if(register_reten_cnt[130] is null, 0, register_reten_cnt[1]) as register_reten_cnt_130_total, register_reten_cnt[130] as register_reten_cnt_130, if(register_reten_cnt[131] is null, 0, register_reten_cnt[1]) as register_reten_cnt_131_total, register_reten_cnt[131] as register_reten_cnt_131, if(register_reten_cnt[132] is null, 0, register_reten_cnt[1]) as register_reten_cnt_132_total, register_reten_cnt[132] as register_reten_cnt_132, if(register_reten_cnt[133] is null, 0, register_reten_cnt[1]) as register_reten_cnt_133_total, register_reten_cnt[133] as register_reten_cnt_133, if(register_reten_cnt[134] is null, 0, register_reten_cnt[1]) as register_reten_cnt_134_total, register_reten_cnt[134] as register_reten_cnt_134, if(register_reten_cnt[135] is null, 0, register_reten_cnt[1]) as register_reten_cnt_135_total, register_reten_cnt[135] as register_reten_cnt_135, if(register_reten_cnt[136] is null, 0, register_reten_cnt[1]) as register_reten_cnt_136_total, register_reten_cnt[136] as register_reten_cnt_136, if(register_reten_cnt[137] is null, 0, register_reten_cnt[1]) as register_reten_cnt_137_total, register_reten_cnt[137] as register_reten_cnt_137, if(register_reten_cnt[138] is null, 0, register_reten_cnt[1]) as register_reten_cnt_138_total, register_reten_cnt[138] as register_reten_cnt_138, if(register_reten_cnt[139] is null, 0, register_reten_cnt[1]) as register_reten_cnt_139_total, register_reten_cnt[139] as register_reten_cnt_139, if(register_reten_cnt[140] is null, 0, register_reten_cnt[1]) as register_reten_cnt_140_total, register_reten_cnt[140] as register_reten_cnt_140, if(register_reten_cnt[141] is null, 0, register_reten_cnt[1]) as register_reten_cnt_141_total, register_reten_cnt[141] as register_reten_cnt_141, if(register_reten_cnt[142] is null, 0, register_reten_cnt[1]) as register_reten_cnt_142_total, register_reten_cnt[142] as register_reten_cnt_142, if(register_reten_cnt[143] is null, 0, register_reten_cnt[1]) as register_reten_cnt_143_total, register_reten_cnt[143] as register_reten_cnt_143, if(register_reten_cnt[144] is null, 0, register_reten_cnt[1]) as register_reten_cnt_144_total, register_reten_cnt[144] as register_reten_cnt_144, if(register_reten_cnt[145] is null, 0, register_reten_cnt[1]) as register_reten_cnt_145_total, register_reten_cnt[145] as register_reten_cnt_145, if(register_reten_cnt[146] is null, 0, register_reten_cnt[1]) as register_reten_cnt_146_total, register_reten_cnt[146] as register_reten_cnt_146, if(register_reten_cnt[147] is null, 0, register_reten_cnt[1]) as register_reten_cnt_147_total, register_reten_cnt[147] as register_reten_cnt_147, if(register_reten_cnt[148] is null, 0, register_reten_cnt[1]) as register_reten_cnt_148_total, register_reten_cnt[148] as register_reten_cnt_148, if(register_reten_cnt[149] is null, 0, register_reten_cnt[1]) as register_reten_cnt_149_total, register_reten_cnt[149] as register_reten_cnt_149, if(register_reten_cnt[150] is null, 0, register_reten_cnt[1]) as register_reten_cnt_150_total, register_reten_cnt[150] as register_reten_cnt_150, if(register_reten_cnt[151] is null, 0, register_reten_cnt[1]) as register_reten_cnt_151_total, register_reten_cnt[151] as register_reten_cnt_151, if(register_reten_cnt[152] is null, 0, register_reten_cnt[1]) as register_reten_cnt_152_total, register_reten_cnt[152] as register_reten_cnt_152, if(register_reten_cnt[153] is null, 0, register_reten_cnt[1]) as register_reten_cnt_153_total, register_reten_cnt[153] as register_reten_cnt_153, if(register_reten_cnt[154] is null, 0, register_reten_cnt[1]) as register_reten_cnt_154_total, register_reten_cnt[154] as register_reten_cnt_154, if(register_reten_cnt[155] is null, 0, register_reten_cnt[1]) as register_reten_cnt_155_total, register_reten_cnt[155] as register_reten_cnt_155, if(register_reten_cnt[156] is null, 0, register_reten_cnt[1]) as register_reten_cnt_156_total, register_reten_cnt[156] as register_reten_cnt_156, if(register_reten_cnt[157] is null, 0, register_reten_cnt[1]) as register_reten_cnt_157_total, register_reten_cnt[157] as register_reten_cnt_157, if(register_reten_cnt[158] is null, 0, register_reten_cnt[1]) as register_reten_cnt_158_total, register_reten_cnt[158] as register_reten_cnt_158, if(register_reten_cnt[159] is null, 0, register_reten_cnt[1]) as register_reten_cnt_159_total, register_reten_cnt[159] as register_reten_cnt_159, if(register_reten_cnt[160] is null, 0, register_reten_cnt[1]) as register_reten_cnt_160_total, register_reten_cnt[160] as register_reten_cnt_160, if(register_reten_cnt[161] is null, 0, register_reten_cnt[1]) as register_reten_cnt_161_total, register_reten_cnt[161] as register_reten_cnt_161, if(register_reten_cnt[162] is null, 0, register_reten_cnt[1]) as register_reten_cnt_162_total, register_reten_cnt[162] as register_reten_cnt_162, if(register_reten_cnt[163] is null, 0, register_reten_cnt[1]) as register_reten_cnt_163_total, register_reten_cnt[163] as register_reten_cnt_163, if(register_reten_cnt[164] is null, 0, register_reten_cnt[1]) as register_reten_cnt_164_total, register_reten_cnt[164] as register_reten_cnt_164, if(register_reten_cnt[165] is null, 0, register_reten_cnt[1]) as register_reten_cnt_165_total, register_reten_cnt[165] as register_reten_cnt_165, if(register_reten_cnt[166] is null, 0, register_reten_cnt[1]) as register_reten_cnt_166_total, register_reten_cnt[166] as register_reten_cnt_166, if(register_reten_cnt[167] is null, 0, register_reten_cnt[1]) as register_reten_cnt_167_total, register_reten_cnt[167] as register_reten_cnt_167, if(register_reten_cnt[168] is null, 0, register_reten_cnt[1]) as register_reten_cnt_168_total, register_reten_cnt[168] as register_reten_cnt_168, if(register_reten_cnt[169] is null, 0, register_reten_cnt[1]) as register_reten_cnt_169_total, register_reten_cnt[169] as register_reten_cnt_169, if(register_reten_cnt[170] is null, 0, register_reten_cnt[1]) as register_reten_cnt_170_total, register_reten_cnt[170] as register_reten_cnt_170, if(register_reten_cnt[171] is null, 0, register_reten_cnt[1]) as register_reten_cnt_171_total, register_reten_cnt[171] as register_reten_cnt_171, if(register_reten_cnt[172] is null, 0, register_reten_cnt[1]) as register_reten_cnt_172_total, register_reten_cnt[172] as register_reten_cnt_172, if(register_reten_cnt[173] is null, 0, register_reten_cnt[1]) as register_reten_cnt_173_total, register_reten_cnt[173] as register_reten_cnt_173, if(register_reten_cnt[174] is null, 0, register_reten_cnt[1]) as register_reten_cnt_174_total, register_reten_cnt[174] as register_reten_cnt_174, if(register_reten_cnt[175] is null, 0, register_reten_cnt[1]) as register_reten_cnt_175_total, register_reten_cnt[175] as register_reten_cnt_175, if(register_reten_cnt[176] is null, 0, register_reten_cnt[1]) as register_reten_cnt_176_total, register_reten_cnt[176] as register_reten_cnt_176, if(register_reten_cnt[177] is null, 0, register_reten_cnt[1]) as register_reten_cnt_177_total, register_reten_cnt[177] as register_reten_cnt_177, if(register_reten_cnt[178] is null, 0, register_reten_cnt[1]) as register_reten_cnt_178_total, register_reten_cnt[178] as register_reten_cnt_178, if(register_reten_cnt[179] is null, 0, register_reten_cnt[1]) as register_reten_cnt_179_total, register_reten_cnt[179] as register_reten_cnt_179, if(register_reten_cnt[180] is null, 0, register_reten_cnt[1]) as register_reten_cnt_180_total, register_reten_cnt[180] as register_reten_cnt_180, if(register_reten_cnt[181] is null, 0, register_reten_cnt[1]) as register_reten_cnt_210_total, register_reten_cnt[181] as register_reten_cnt_210, if(register_reten_cnt[182] is null, 0, register_reten_cnt[1]) as register_reten_cnt_240_total, register_reten_cnt[182] as register_reten_cnt_240, if(register_reten_cnt[183] is null, 0, register_reten_cnt[1]) as register_reten_cnt_270_total, register_reten_cnt[183] as register_reten_cnt_270, if(register_reten_cnt[184] is null, 0, register_reten_cnt[1]) as register_reten_cnt_300_total, register_reten_cnt[184] as register_reten_cnt_300, if(register_reten_cnt[185] is null, 0, register_reten_cnt[1]) as register_reten_cnt_330_total, register_reten_cnt[185] as register_reten_cnt_330, if(register_reten_cnt[186] is null, 0, register_reten_cnt[1]) as register_reten_cnt_360_total, register_reten_cnt[186] as register_reten_cnt_360, pure_reten_cnt[1] as pure_reten_cnt_1, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, pure_reten_cnt[2] as pure_reten_cnt_2, if(pure_reten_cnt[3] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_3_total, pure_reten_cnt[3] as pure_reten_cnt_3, if(pure_reten_cnt[4] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_4_total, pure_reten_cnt[4] as pure_reten_cnt_4, if(pure_reten_cnt[5] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_5_total, pure_reten_cnt[5] as pure_reten_cnt_5, if(pure_reten_cnt[6] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_6_total, pure_reten_cnt[6] as pure_reten_cnt_6, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, pure_reten_cnt[7] as pure_reten_cnt_7, if(pure_reten_cnt[8] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_8_total, pure_reten_cnt[8] as pure_reten_cnt_8, if(pure_reten_cnt[9] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_9_total, pure_reten_cnt[9] as pure_reten_cnt_9, if(pure_reten_cnt[10] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_10_total, pure_reten_cnt[10] as pure_reten_cnt_10, if(pure_reten_cnt[11] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_11_total, pure_reten_cnt[11] as pure_reten_cnt_11, if(pure_reten_cnt[12] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_12_total, pure_reten_cnt[12] as pure_reten_cnt_12, if(pure_reten_cnt[13] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_13_total, pure_reten_cnt[13] as pure_reten_cnt_13, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, pure_reten_cnt[14] as pure_reten_cnt_14, if(pure_reten_cnt[15] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_15_total, pure_reten_cnt[15] as pure_reten_cnt_15, if(pure_reten_cnt[16] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_16_total, pure_reten_cnt[16] as pure_reten_cnt_16, if(pure_reten_cnt[17] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_17_total, pure_reten_cnt[17] as pure_reten_cnt_17, if(pure_reten_cnt[18] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_18_total, pure_reten_cnt[18] as pure_reten_cnt_18, if(pure_reten_cnt[19] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_19_total, pure_reten_cnt[19] as pure_reten_cnt_19, if(pure_reten_cnt[20] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_20_total, pure_reten_cnt[20] as pure_reten_cnt_20, if(pure_reten_cnt[21] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_21_total, pure_reten_cnt[21] as pure_reten_cnt_21, if(pure_reten_cnt[22] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_22_total, pure_reten_cnt[22] as pure_reten_cnt_22, if(pure_reten_cnt[23] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_23_total, pure_reten_cnt[23] as pure_reten_cnt_23, if(pure_reten_cnt[24] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_24_total, pure_reten_cnt[24] as pure_reten_cnt_24, if(pure_reten_cnt[25] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_25_total, pure_reten_cnt[25] as pure_reten_cnt_25, if(pure_reten_cnt[26] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_26_total, pure_reten_cnt[26] as pure_reten_cnt_26, if(pure_reten_cnt[27] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_27_total, pure_reten_cnt[27] as pure_reten_cnt_27, if(pure_reten_cnt[28] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_28_total, pure_reten_cnt[28] as pure_reten_cnt_28, if(pure_reten_cnt[29] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_29_total, pure_reten_cnt[29] as pure_reten_cnt_29, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[30] as pure_reten_cnt_30, if(pure_reten_cnt[31] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_31_total, pure_reten_cnt[31] as pure_reten_cnt_31, if(pure_reten_cnt[32] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_32_total, pure_reten_cnt[32] as pure_reten_cnt_32, if(pure_reten_cnt[33] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_33_total, pure_reten_cnt[33] as pure_reten_cnt_33, if(pure_reten_cnt[34] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_34_total, pure_reten_cnt[34] as pure_reten_cnt_34, if(pure_reten_cnt[35] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_35_total, pure_reten_cnt[35] as pure_reten_cnt_35, if(pure_reten_cnt[36] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_36_total, pure_reten_cnt[36] as pure_reten_cnt_36, if(pure_reten_cnt[37] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_37_total, pure_reten_cnt[37] as pure_reten_cnt_37, if(pure_reten_cnt[38] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_38_total, pure_reten_cnt[38] as pure_reten_cnt_38, if(pure_reten_cnt[39] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_39_total, pure_reten_cnt[39] as pure_reten_cnt_39, if(pure_reten_cnt[40] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_40_total, pure_reten_cnt[40] as pure_reten_cnt_40, if(pure_reten_cnt[41] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_41_total, pure_reten_cnt[41] as pure_reten_cnt_41, if(pure_reten_cnt[42] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_42_total, pure_reten_cnt[42] as pure_reten_cnt_42, if(pure_reten_cnt[43] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_43_total, pure_reten_cnt[43] as pure_reten_cnt_43, if(pure_reten_cnt[44] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_44_total, pure_reten_cnt[44] as pure_reten_cnt_44, if(pure_reten_cnt[45] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_45_total, pure_reten_cnt[45] as pure_reten_cnt_45, if(pure_reten_cnt[46] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_46_total, pure_reten_cnt[46] as pure_reten_cnt_46, if(pure_reten_cnt[47] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_47_total, pure_reten_cnt[47] as pure_reten_cnt_47, if(pure_reten_cnt[48] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_48_total, pure_reten_cnt[48] as pure_reten_cnt_48, if(pure_reten_cnt[49] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_49_total, pure_reten_cnt[49] as pure_reten_cnt_49, if(pure_reten_cnt[50] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_50_total, pure_reten_cnt[50] as pure_reten_cnt_50, if(pure_reten_cnt[51] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_51_total, pure_reten_cnt[51] as pure_reten_cnt_51, if(pure_reten_cnt[52] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_52_total, pure_reten_cnt[52] as pure_reten_cnt_52, if(pure_reten_cnt[53] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_53_total, pure_reten_cnt[53] as pure_reten_cnt_53, if(pure_reten_cnt[54] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_54_total, pure_reten_cnt[54] as pure_reten_cnt_54, if(pure_reten_cnt[55] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_55_total, pure_reten_cnt[55] as pure_reten_cnt_55, if(pure_reten_cnt[56] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_56_total, pure_reten_cnt[56] as pure_reten_cnt_56, if(pure_reten_cnt[57] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_57_total, pure_reten_cnt[57] as pure_reten_cnt_57, if(pure_reten_cnt[58] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_58_total, pure_reten_cnt[58] as pure_reten_cnt_58, if(pure_reten_cnt[59] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_59_total, pure_reten_cnt[59] as pure_reten_cnt_59, if(pure_reten_cnt[60] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_60_total, pure_reten_cnt[60] as pure_reten_cnt_60, if(pure_reten_cnt[61] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_61_total, pure_reten_cnt[61] as pure_reten_cnt_61, if(pure_reten_cnt[62] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_62_total, pure_reten_cnt[62] as pure_reten_cnt_62, if(pure_reten_cnt[63] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_63_total, pure_reten_cnt[63] as pure_reten_cnt_63, if(pure_reten_cnt[64] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_64_total, pure_reten_cnt[64] as pure_reten_cnt_64, if(pure_reten_cnt[65] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_65_total, pure_reten_cnt[65] as pure_reten_cnt_65, if(pure_reten_cnt[66] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_66_total, pure_reten_cnt[66] as pure_reten_cnt_66, if(pure_reten_cnt[67] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_67_total, pure_reten_cnt[67] as pure_reten_cnt_67, if(pure_reten_cnt[68] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_68_total, pure_reten_cnt[68] as pure_reten_cnt_68, if(pure_reten_cnt[69] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_69_total, pure_reten_cnt[69] as pure_reten_cnt_69, if(pure_reten_cnt[70] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_70_total, pure_reten_cnt[70] as pure_reten_cnt_70, if(pure_reten_cnt[71] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_71_total, pure_reten_cnt[71] as pure_reten_cnt_71, if(pure_reten_cnt[72] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_72_total, pure_reten_cnt[72] as pure_reten_cnt_72, if(pure_reten_cnt[73] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_73_total, pure_reten_cnt[73] as pure_reten_cnt_73, if(pure_reten_cnt[74] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_74_total, pure_reten_cnt[74] as pure_reten_cnt_74, if(pure_reten_cnt[75] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_75_total, pure_reten_cnt[75] as pure_reten_cnt_75, if(pure_reten_cnt[76] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_76_total, pure_reten_cnt[76] as pure_reten_cnt_76, if(pure_reten_cnt[77] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_77_total, pure_reten_cnt[77] as pure_reten_cnt_77, if(pure_reten_cnt[78] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_78_total, pure_reten_cnt[78] as pure_reten_cnt_78, if(pure_reten_cnt[79] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_79_total, pure_reten_cnt[79] as pure_reten_cnt_79, if(pure_reten_cnt[80] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_80_total, pure_reten_cnt[80] as pure_reten_cnt_80, if(pure_reten_cnt[81] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_81_total, pure_reten_cnt[81] as pure_reten_cnt_81, if(pure_reten_cnt[82] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_82_total, pure_reten_cnt[82] as pure_reten_cnt_82, if(pure_reten_cnt[83] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_83_total, pure_reten_cnt[83] as pure_reten_cnt_83, if(pure_reten_cnt[84] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_84_total, pure_reten_cnt[84] as pure_reten_cnt_84, if(pure_reten_cnt[85] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_85_total, pure_reten_cnt[85] as pure_reten_cnt_85, if(pure_reten_cnt[86] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_86_total, pure_reten_cnt[86] as pure_reten_cnt_86, if(pure_reten_cnt[87] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_87_total, pure_reten_cnt[87] as pure_reten_cnt_87, if(pure_reten_cnt[88] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_88_total, pure_reten_cnt[88] as pure_reten_cnt_88, if(pure_reten_cnt[89] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_89_total, pure_reten_cnt[89] as pure_reten_cnt_89, if(pure_reten_cnt[90] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_90_total, pure_reten_cnt[90] as pure_reten_cnt_90, if(pure_reten_cnt[91] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_91_total, pure_reten_cnt[91] as pure_reten_cnt_91, if(pure_reten_cnt[92] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_92_total, pure_reten_cnt[92] as pure_reten_cnt_92, if(pure_reten_cnt[93] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_93_total, pure_reten_cnt[93] as pure_reten_cnt_93, if(pure_reten_cnt[94] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_94_total, pure_reten_cnt[94] as pure_reten_cnt_94, if(pure_reten_cnt[95] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_95_total, pure_reten_cnt[95] as pure_reten_cnt_95, if(pure_reten_cnt[96] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_96_total, pure_reten_cnt[96] as pure_reten_cnt_96, if(pure_reten_cnt[97] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_97_total, pure_reten_cnt[97] as pure_reten_cnt_97, if(pure_reten_cnt[98] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_98_total, pure_reten_cnt[98] as pure_reten_cnt_98, if(pure_reten_cnt[99] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_99_total, pure_reten_cnt[99] as pure_reten_cnt_99, if(pure_reten_cnt[100] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_100_total, pure_reten_cnt[100] as pure_reten_cnt_100, if(pure_reten_cnt[101] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_101_total, pure_reten_cnt[101] as pure_reten_cnt_101, if(pure_reten_cnt[102] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_102_total, pure_reten_cnt[102] as pure_reten_cnt_102, if(pure_reten_cnt[103] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_103_total, pure_reten_cnt[103] as pure_reten_cnt_103, if(pure_reten_cnt[104] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_104_total, pure_reten_cnt[104] as pure_reten_cnt_104, if(pure_reten_cnt[105] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_105_total, pure_reten_cnt[105] as pure_reten_cnt_105, if(pure_reten_cnt[106] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_106_total, pure_reten_cnt[106] as pure_reten_cnt_106, if(pure_reten_cnt[107] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_107_total, pure_reten_cnt[107] as pure_reten_cnt_107, if(pure_reten_cnt[108] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_108_total, pure_reten_cnt[108] as pure_reten_cnt_108, if(pure_reten_cnt[109] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_109_total, pure_reten_cnt[109] as pure_reten_cnt_109, if(pure_reten_cnt[110] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_110_total, pure_reten_cnt[110] as pure_reten_cnt_110, if(pure_reten_cnt[111] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_111_total, pure_reten_cnt[111] as pure_reten_cnt_111, if(pure_reten_cnt[112] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_112_total, pure_reten_cnt[112] as pure_reten_cnt_112, if(pure_reten_cnt[113] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_113_total, pure_reten_cnt[113] as pure_reten_cnt_113, if(pure_reten_cnt[114] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_114_total, pure_reten_cnt[114] as pure_reten_cnt_114, if(pure_reten_cnt[115] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_115_total, pure_reten_cnt[115] as pure_reten_cnt_115, if(pure_reten_cnt[116] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_116_total, pure_reten_cnt[116] as pure_reten_cnt_116, if(pure_reten_cnt[117] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_117_total, pure_reten_cnt[117] as pure_reten_cnt_117, if(pure_reten_cnt[118] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_118_total, pure_reten_cnt[118] as pure_reten_cnt_118, if(pure_reten_cnt[119] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_119_total, pure_reten_cnt[119] as pure_reten_cnt_119, if(pure_reten_cnt[120] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_120_total, pure_reten_cnt[120] as pure_reten_cnt_120, if(pure_reten_cnt[121] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_121_total, pure_reten_cnt[121] as pure_reten_cnt_121, if(pure_reten_cnt[122] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_122_total, pure_reten_cnt[122] as pure_reten_cnt_122, if(pure_reten_cnt[123] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_123_total, pure_reten_cnt[123] as pure_reten_cnt_123, if(pure_reten_cnt[124] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_124_total, pure_reten_cnt[124] as pure_reten_cnt_124, if(pure_reten_cnt[125] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_125_total, pure_reten_cnt[125] as pure_reten_cnt_125, if(pure_reten_cnt[126] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_126_total, pure_reten_cnt[126] as pure_reten_cnt_126, if(pure_reten_cnt[127] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_127_total, pure_reten_cnt[127] as pure_reten_cnt_127, if(pure_reten_cnt[128] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_128_total, pure_reten_cnt[128] as pure_reten_cnt_128, if(pure_reten_cnt[129] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_129_total, pure_reten_cnt[129] as pure_reten_cnt_129, if(pure_reten_cnt[130] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_130_total, pure_reten_cnt[130] as pure_reten_cnt_130, if(pure_reten_cnt[131] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_131_total, pure_reten_cnt[131] as pure_reten_cnt_131, if(pure_reten_cnt[132] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_132_total, pure_reten_cnt[132] as pure_reten_cnt_132, if(pure_reten_cnt[133] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_133_total, pure_reten_cnt[133] as pure_reten_cnt_133, if(pure_reten_cnt[134] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_134_total, pure_reten_cnt[134] as pure_reten_cnt_134, if(pure_reten_cnt[135] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_135_total, pure_reten_cnt[135] as pure_reten_cnt_135, if(pure_reten_cnt[136] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_136_total, pure_reten_cnt[136] as pure_reten_cnt_136, if(pure_reten_cnt[137] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_137_total, pure_reten_cnt[137] as pure_reten_cnt_137, if(pure_reten_cnt[138] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_138_total, pure_reten_cnt[138] as pure_reten_cnt_138, if(pure_reten_cnt[139] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_139_total, pure_reten_cnt[139] as pure_reten_cnt_139, if(pure_reten_cnt[140] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_140_total, pure_reten_cnt[140] as pure_reten_cnt_140, if(pure_reten_cnt[141] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_141_total, pure_reten_cnt[141] as pure_reten_cnt_141, if(pure_reten_cnt[142] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_142_total, pure_reten_cnt[142] as pure_reten_cnt_142, if(pure_reten_cnt[143] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_143_total, pure_reten_cnt[143] as pure_reten_cnt_143, if(pure_reten_cnt[144] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_144_total, pure_reten_cnt[144] as pure_reten_cnt_144, if(pure_reten_cnt[145] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_145_total, pure_reten_cnt[145] as pure_reten_cnt_145, if(pure_reten_cnt[146] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_146_total, pure_reten_cnt[146] as pure_reten_cnt_146, if(pure_reten_cnt[147] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_147_total, pure_reten_cnt[147] as pure_reten_cnt_147, if(pure_reten_cnt[148] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_148_total, pure_reten_cnt[148] as pure_reten_cnt_148, if(pure_reten_cnt[149] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_149_total, pure_reten_cnt[149] as pure_reten_cnt_149, if(pure_reten_cnt[150] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_150_total, pure_reten_cnt[150] as pure_reten_cnt_150, if(pure_reten_cnt[151] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_151_total, pure_reten_cnt[151] as pure_reten_cnt_151, if(pure_reten_cnt[152] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_152_total, pure_reten_cnt[152] as pure_reten_cnt_152, if(pure_reten_cnt[153] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_153_total, pure_reten_cnt[153] as pure_reten_cnt_153, if(pure_reten_cnt[154] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_154_total, pure_reten_cnt[154] as pure_reten_cnt_154, if(pure_reten_cnt[155] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_155_total, pure_reten_cnt[155] as pure_reten_cnt_155, if(pure_reten_cnt[156] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_156_total, pure_reten_cnt[156] as pure_reten_cnt_156, if(pure_reten_cnt[157] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_157_total, pure_reten_cnt[157] as pure_reten_cnt_157, if(pure_reten_cnt[158] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_158_total, pure_reten_cnt[158] as pure_reten_cnt_158, if(pure_reten_cnt[159] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_159_total, pure_reten_cnt[159] as pure_reten_cnt_159, if(pure_reten_cnt[160] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_160_total, pure_reten_cnt[160] as pure_reten_cnt_160, if(pure_reten_cnt[161] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_161_total, pure_reten_cnt[161] as pure_reten_cnt_161, if(pure_reten_cnt[162] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_162_total, pure_reten_cnt[162] as pure_reten_cnt_162, if(pure_reten_cnt[163] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_163_total, pure_reten_cnt[163] as pure_reten_cnt_163, if(pure_reten_cnt[164] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_164_total, pure_reten_cnt[164] as pure_reten_cnt_164, if(pure_reten_cnt[165] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_165_total, pure_reten_cnt[165] as pure_reten_cnt_165, if(pure_reten_cnt[166] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_166_total, pure_reten_cnt[166] as pure_reten_cnt_166, if(pure_reten_cnt[167] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_167_total, pure_reten_cnt[167] as pure_reten_cnt_167, if(pure_reten_cnt[168] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_168_total, pure_reten_cnt[168] as pure_reten_cnt_168, if(pure_reten_cnt[169] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_169_total, pure_reten_cnt[169] as pure_reten_cnt_169, if(pure_reten_cnt[170] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_170_total, pure_reten_cnt[170] as pure_reten_cnt_170, if(pure_reten_cnt[171] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_171_total, pure_reten_cnt[171] as pure_reten_cnt_171, if(pure_reten_cnt[172] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_172_total, pure_reten_cnt[172] as pure_reten_cnt_172, if(pure_reten_cnt[173] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_173_total, pure_reten_cnt[173] as pure_reten_cnt_173, if(pure_reten_cnt[174] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_174_total, pure_reten_cnt[174] as pure_reten_cnt_174, if(pure_reten_cnt[175] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_175_total, pure_reten_cnt[175] as pure_reten_cnt_175, if(pure_reten_cnt[176] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_176_total, pure_reten_cnt[176] as pure_reten_cnt_176, if(pure_reten_cnt[177] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_177_total, pure_reten_cnt[177] as pure_reten_cnt_177, if(pure_reten_cnt[178] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_178_total, pure_reten_cnt[178] as pure_reten_cnt_178, if(pure_reten_cnt[179] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_179_total, pure_reten_cnt[179] as pure_reten_cnt_179, if(pure_reten_cnt[180] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_180_total, pure_reten_cnt[180] as pure_reten_cnt_180, if(pure_reten_cnt[181] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_210_total, pure_reten_cnt[181] as pure_reten_cnt_210, if(pure_reten_cnt[182] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_240_total, pure_reten_cnt[182] as pure_reten_cnt_240, if(pure_reten_cnt[183] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_270_total, pure_reten_cnt[183] as pure_reten_cnt_270, if(pure_reten_cnt[184] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_300_total, pure_reten_cnt[184] as pure_reten_cnt_300, if(pure_reten_cnt[185] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_330_total, pure_reten_cnt[185] as pure_reten_cnt_330, if(pure_reten_cnt[186] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_360_total, pure_reten_cnt[186] as pure_reten_cnt_360 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${sub_channel} ",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "sub_channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "user_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300223",
    "ds_schema": "ba",
    "set_name": "离线数据集支付渠道总计",
    "set_type": "sql",
    "set_sql": "SELECT sum(pay_amt)/max(avg_pay_amt_per_day) AS pay_amt FROM( SELECT pay_channel, sum(pay_amt) as pay_amt, 0 as avg_pay_amt_per_day FROM mt_ads.ads_decismart_pay_channel_di a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE definition_type = '0') b ON a.country = b.country_code WHERE ${logymd} and pay_channel is not null and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${arcade_label} GROUP BY pay_channel UNION ALL SELECT 'total' as pay_channel, 0 as pay_amt, count(distinct logymd) as avg_pay_amt_per_day FROM mt_ads.ads_decismart_pay_channel_di a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE definition_type = '0' ) b ON a.country = b.country_code WHERE ${logymd} and pay_channel is not null and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${arcade_label} ) t",
    "wide_table": "mt_ads.ads_decismart_pay_channel_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_channel_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_pay_channel_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "arcade_label"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "arcade_label"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300224",
    "ds_schema": "ba",
    "set_name": "nova国家下拉框配置",
    "set_type": "sql",
    "set_sql": "select * from mt_dim.dim_decismart_app_zone_country_df where  ${appname} and ${region} and ${country_code} and ${definition_type}",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_decismart_app_zone_country_df"
    ],
    "tables": [
      "mt_dim.dim_decismart_app_zone_country_df"
    ],
    "placeholders": [
      "appname",
      "region",
      "country_code",
      "definition_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country_code"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300225",
    "ds_schema": "ba",
    "set_name": "实时指标卡-nova-活跃",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, network , max(day_cnt) AS day_cnt FROM mt_ads_realtime.realtime_login a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type} and ${appname}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))) / 300), 512)) GROUP BY logymd, region, country, network",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "real_point"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "compare_real_point"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [
      "real_point",
      "compare_real_point"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300226",
    "ds_schema": "ba",
    "set_name": "实时指标卡-nova-收入",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_amt) as day_amt from( select granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt from mt_ads_realtime.realtime_charge) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300227",
    "ds_schema": "ba",
    "set_name": "实时指标卡nova—新增",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_create_role) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300228",
    "ds_schema": "ba",
    "set_name": "实时概览指标卡nova-新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} AND point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))) / 300), 512)) GROUP BY logymd, region, country",
    "wide_table": "mt_ads_realtime.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300229",
    "ds_schema": "ba",
    "set_name": "实时指标卡nova——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT max(online_num) AS online_num, max(online_num) AS pcu , ROUND(sum(online_num) /(max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_nova_cube_view WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))) / 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name}",
    "wide_table": "mt_ads_realtime.realtime_online_nova_cube_view",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300230",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图nova——活跃",
    "set_type": "sql",
    "set_sql": " SELECT five_min.logymd as logymd, five_min.point as point, five_min.day_cnt as day_cnt, hour.point_cnt as point_cnt FROM( SELECT logymd, point, sum(point_cnt) AS point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_login a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN ( SELECT logymd, point, sum(point_cnt) as point_cnt FROM mt_ads_realtime.realtime_login_hour a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} GROUP BY logymd, point) as hour on five_min.logymd = hour.logymd and five_min.point = hour.point ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300231",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图nova——收入",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_amt) AS point_amt, sum(CASE WHEN original_point = max_point_in_hour THEN day_amt ELSE 0 END) AS day_amt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_amt, day_amt FROM mt_ads_realtime.realtime_charge a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}) AS tempView GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300232",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图nova——arpu",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select logymd, point, sum(point_cnt) as dau_point_cnt, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point), t_dau_hour_view as( select logymd, point, sum(point_cnt) as dau_point_cnt from mt_ads_realtime.realtime_login_hour a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point), t_charge_view as( select logymd, point, sum(point_amt) as charge_point_amt, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point), t_view as( select COALESCE(dau.logymd, charge.logymd) as logymd, COALESCE(dau.point, charge.point) as point, charge_point_amt, dau_point_cnt, charge_day_amt, dau_day_cnt from t_charge_view charge full join t_dau_view dau on charge.logymd = dau.logymd and charge.point = dau.point) SELECT five_min.logymd as logymd, five_min.point as point, five_min.charge_point_amt as charge_point_amt, hour.dau_point_cnt as dau_point_cnt, five_min.charge_day_amt as charge_day_amt, five_min.dau_day_cnt as dau_day_cnt from( SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN charge_point_amt ELSE 0 END) AS charge_point_amt, sum(CASE WHEN original_point = max_point_in_hour THEN dau_point_cnt ELSE 0 END) AS dau_point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN charge_day_amt ELSE 0 END) AS charge_day_amt, sum(CASE WHEN original_point = max_point_in_hour THEN dau_day_cnt ELSE 0 END) AS dau_day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, SUM(charge_point_amt) OVER (PARTITION BY logymd, FLOOR(point / 12)) as charge_point_amt, dau_point_cnt, charge_day_amt, dau_day_cnt from t_view) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN t_dau_hour_view as hour on five_min.logymd = hour.logymd and five_min.point = hour.point ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300233",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图nova——新增",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_cnt) AS point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_create_role a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}) AS tempView GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300234",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图nova——新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN login_day_cnt ELSE 0 END) AS login_day_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN create_role_day_cnt ELSE 0 END) AS create_role_day_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN login_day_cnt_7d ELSE 0 END) AS login_day_cnt_7d, sum(CASE WHEN original_point = max_point_in_hour THEN create_role_day_cnt_7d ELSE 0 END) AS create_role_day_cnt_7d from( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}) AS tempView GROUP BY logymd, point ",
    "wide_table": "mt_ads_realtime.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300235",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——pcu/acu",
    "set_type": "sql",
    "set_sql": " WITH t AS( SELECT logymd, point, country, region , SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_nova_cube_view WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point), t_pcu AS( SELECT logymd, point, SUM(online_num) AS online_num , MAX(SUM(online_num)) OVER(PARTITION BY logymd ORDER BY point) AS pcu , AVG(SUM(online_num)) OVER(PARTITION BY logymd ORDER BY point) AS acu FROM t GROUP BY logymd, point), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu , online_num_acu / (point + 1) AS acu FROM ( SELECT *, max(pcu) OVER (PARTITION BY logymd ORDER BY point) AS max_pcu , sum(online_num) OVER (PARTITION BY logymd ORDER BY point) AS online_num_acu FROM ( SELECT COALESCE(t_pcu.logymd, t_incr.logymd) AS logymd , COALESCE(t_pcu.point, t_incr.point) AS point , COALESCE(t_pcu.online_num, 0) AS online_num , COALESCE(t_pcu.pcu, 0) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point ) t ) t ) SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN online_num ELSE 0 END) AS online_num, sum(CASE WHEN original_point = max_point_in_hour THEN pcu ELSE 0 END) AS pcu, sum(CASE WHEN original_point = max_point_in_hour THEN acu ELSE 0 END) AS acu FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, MAX(online_num) OVER (PARTITION BY logymd, FLOOR(point / 12)) as online_num, pcu, acu FROM t_all WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT_EACH}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))) / 300), 512))) AS tempView GROUP BY logymd, point ",
    "wide_table": "mt_ads_realtime.realtime_online_nova_cube_view",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "dim_tables": [
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view",
      "mt_dim.dim_point"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300236",
    "ds_schema": "ba",
    "set_name": "实时分区域数据nova——活跃",
    "set_type": "sql",
    "set_sql": " select country, region, max(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_login) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300237",
    "ds_schema": "ba",
    "set_name": "实时分国家数据nova——活跃",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_cnt) as day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims",
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300238",
    "ds_schema": "ba",
    "set_name": "实时分区域数据nova——收入",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_amt) as day_amt from( select granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt from mt_ads_realtime.realtime_charge) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300239",
    "ds_schema": "ba",
    "set_name": "实时分国家数据nova——收入",
    "set_type": "sql",
    "set_sql": " select logymd ${pushdown_dims}, max(day_amt) as day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims",
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300240",
    "ds_schema": "ba",
    "set_name": "实时分国家数据nova—新增",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_cnt) as day_cnt from mt_ads_realtime.realtime_create_role a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims",
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300241",
    "ds_schema": "ba",
    "set_name": "实时分区域数据nova——新增留存",
    "set_type": "sql",
    "set_sql": "select country, region, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d from( select granularity_type, date_type, appname, logymd, point, country, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d from mt_ads_realtime.realtime_create_role_retention) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region ",
    "wide_table": "mt_ads_realtime.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300242",
    "ds_schema": "ba",
    "set_name": "实时分区域数据nova——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT region, max(online_num) AS pcu , ROUND(sum(online_num) /(max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_nova_cube_view WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))) / 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY region",
    "wide_table": "mt_ads_realtime.realtime_online_nova_cube_view",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300243",
    "ds_schema": "ba",
    "set_name": "实时分国家数据nova—pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT country, max(online_num) AS pcu , ROUND(sum(online_num) /(max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_nova_cube_view WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))) / 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country",
    "wide_table": "mt_ads_realtime.realtime_online_nova_cube_view",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300244",
    "ds_schema": "ba",
    "set_name": "实时指标汇总nova-包含留存",
    "set_type": "sql",
    "set_sql": "SELECT CASE WHEN t1.region IS NOT NULL THEN t1.region WHEN t2.region IS NOT NULL THEN t2.region END AS region , CASE WHEN t1.country IS NOT NULL THEN t1.country WHEN t2.country IS NOT NULL THEN t2.country END AS country, t1.active_cnt, t1.create_role_cnt, t1.recurring_cnt, t1.charge_amt , t1.create_role_day_cnt, t1.login_day_cnt, t1.create_role_day_cnt_7d, t1.login_day_cnt_7d, t2.pcu, t2.acu FROM( SELECT country, region, max(active_cnt) AS active_cnt , max(create_role_cnt) AS create_role_cnt, max(recurring_cnt) AS recurring_cnt , max(charge_amt) AS charge_amt, null AS pcu, null AS acu, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d, max(login_day_cnt_7d) AS login_day_cnt_7d FROM ( SELECT granularity_type, date_type, appname, logymd, point , country, day_cnt AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_login UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, day_cnt AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_create_role UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, day_cnt AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_recurring UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , day_amt AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_charge UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, create_role_day_cnt, login_day_cnt, create_role_day_cnt_7d, login_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention) a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region) t1 FULL JOIN ( SELECT country, region, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_nova_cube_view WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country, region) t2 ON t1.country = t2.country AND t1.region = t2.region ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_ads_realtime.realtime_online_nova_cube_view"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_ads_realtime.realtime_online_nova_cube_view",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300245",
    "ds_schema": "ba",
    "set_name": "实时概览-指标汇总nova-ARPU",
    "set_type": "sql",
    "set_sql": "%{ #dims.isEmpty() ? 'with t_dau_view as( select point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point), t_charge_view as( select point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point) select charge_day_amt, dau_day_cnt from ( select charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.point = dau.point) tt1 where rnk = 1 ' : (#dims.size() == 1 && #dims.contains('region') ? 'with t_dau_view as( select region, point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, point), t_charge_view as( select region, point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, point) select region, charge_day_amt, dau_day_cnt from ( select dau.region, charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.region = dau.region and charge.point = dau.point) tt1 where rnk = 1' : 'with t_dau_view as( select region, country, point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, country, point), t_charge_view as( select region, country, point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, country, point) select region, country, charge_day_amt, dau_day_cnt from ( select dau.region, dau.country, charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.region = dau.region and charge.country = dau.country and charge.point = dau.point) tt1 where rnk = 1')}",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300246",
    "ds_schema": "ba",
    "set_name": "nova离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${user_type} group by date_range",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300247",
    "ds_schema": "ba",
    "set_name": "nova离线Roger指标卡数据集-分区域活跃回流数据",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${user_type} group by logymd, region",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300248",
    "ds_schema": "ba",
    "set_name": "nova离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, a.country as country, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${user_type} group by logymd, region, country",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300249",
    "ds_schema": "ba",
    "set_name": "nova离线数据集-新增留存",
    "set_type": "sql",
    "set_sql": " select logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${user_type} ",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300250",
    "ds_schema": "ba",
    "set_name": "nova离线数据集-新增留存",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[30] as register_reten_cnt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type} and ${appname}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300251",
    "ds_schema": "ba",
    "set_name": "nova自定义数据集离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": " select date_range as date_range ${pushdown_dims}, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by date_range ${pushdown_dims} ",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300252",
    "ds_schema": "ba",
    "set_name": "实时分区域数据nova——新增",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_create_role) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_nova where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '#{zone_type}')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300253",
    "ds_schema": "ba",
    "set_name": "舆情分析关键词评论趋势NEW",
    "set_type": "sql",
    "set_sql": "WITH all_data AS( SELECT logymd, sum(review_cnt) as all_review_cnt FROM `mt_ads`.`ads_gamebi_public_opinion_keyword_df` WHERE dt = ( SELECT max(dt) FROM `mt_ads`.`ads_gamebi_public_opinion_keyword_df`) AND granularity_type = 'all' AND ${logymd} AND ${game_name} AND ${language_en} AND ${star_level} GROUP BY logymd ), keyword_data AS ( SELECT logymd, sum(review_cnt) as keyword_review_cnt FROM `mt_ads`.`ads_gamebi_public_opinion_keyword_df` WHERE dt = ( SELECT max(dt) FROM `mt_ads`.`ads_gamebi_public_opinion_keyword_df` ) AND granularity_type = 'keyword' AND ${logymd} AND ${game_name} AND ${language_en} AND ${category1} AND ${category2} AND ${keyword_en} AND ${star_level} GROUP BY logymd ) SELECT COALESCE(a.logymd, k.logymd) AS logymd, a.all_review_cnt, k.keyword_review_cnt, k.keyword_review_cnt/a.all_review_cnt as review_cnt_ratio FROM all_data a FULL OUTER JOIN keyword_data k ON a.logymd = k.logymd",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [
      "logymd",
      "game_name",
      "language_en",
      "star_level",
      "category1",
      "category2",
      "keyword_en"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "game_name"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "language_en"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "category1"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "category2"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "keyword_en"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "star_level"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300254",
    "ds_schema": "ba",
    "set_name": "收入分析cube表数据集-月度充值渗透率",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, network_group, pay_grade, register_dur, pay_cnt, active_cnt_period as active_cnt, zeropointone_usd_pay_cnt, 2usd_pay_cnt, 1usd_pay_cnt, 5usd_pay_cnt, 10usd_pay_cnt, 20usd_pay_cnt, pay_cnt as pay_cnt_month, 2usd_pay_cnt as 2usd_pay_cnt_month, 1usd_pay_cnt as 1usd_pay_cnt_month, 5usd_pay_cnt as 5usd_pay_cnt_month, 10usd_pay_cnt as 10usd_pay_cnt_month, 20usd_pay_cnt as 20usd_pay_cnt_month, zeropointone_usd_pay_cnt as zeropointone_usd_pay_cnt_month from mt_ads_pre.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur}",
    "wide_table": "mt_ads_pre.ads_decismart_pay_cube_di",
    "fact_tables": [
      "mt_ads_pre.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_pre.ads_decismart_pay_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "amt_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "grouping_name"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "amt_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "register_dur"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300255",
    "ds_schema": "ba",
    "set_name": "离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by date_range",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300256",
    "ds_schema": "ba",
    "set_name": "经分二级指标非cube数据卡牌PRO",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, country, region, indicator_map from mt_ads.ads_gamebi_roger_secondary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type}",
    "wide_table": "mt_ads.ads_gamebi_roger_secondary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_secondary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_secondary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300257",
    "ds_schema": "ba",
    "set_name": "离线数据集-留存1-180每天210/240/270/300/330/360",
    "set_type": "sql",
    "set_sql": "select logymd, register_reten_cnt[1] as register_reten_cnt_1, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, register_reten_cnt[2] as register_reten_cnt_2, if(register_reten_cnt[3] is null, 0, register_reten_cnt[1]) as register_reten_cnt_3_total, register_reten_cnt[3] as register_reten_cnt_3, if(register_reten_cnt[4] is null, 0, register_reten_cnt[1]) as register_reten_cnt_4_total, register_reten_cnt[4] as register_reten_cnt_4, if(register_reten_cnt[5] is null, 0, register_reten_cnt[1]) as register_reten_cnt_5_total, register_reten_cnt[5] as register_reten_cnt_5, if(register_reten_cnt[6] is null, 0, register_reten_cnt[1]) as register_reten_cnt_6_total, register_reten_cnt[6] as register_reten_cnt_6, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, register_reten_cnt[7] as register_reten_cnt_7, if(register_reten_cnt[8] is null, 0, register_reten_cnt[1]) as register_reten_cnt_8_total, register_reten_cnt[8] as register_reten_cnt_8, if(register_reten_cnt[9] is null, 0, register_reten_cnt[1]) as register_reten_cnt_9_total, register_reten_cnt[9] as register_reten_cnt_9, if(register_reten_cnt[10] is null, 0, register_reten_cnt[1]) as register_reten_cnt_10_total, register_reten_cnt[10] as register_reten_cnt_10, if(register_reten_cnt[11] is null, 0, register_reten_cnt[1]) as register_reten_cnt_11_total, register_reten_cnt[11] as register_reten_cnt_11, if(register_reten_cnt[12] is null, 0, register_reten_cnt[1]) as register_reten_cnt_12_total, register_reten_cnt[12] as register_reten_cnt_12, if(register_reten_cnt[13] is null, 0, register_reten_cnt[1]) as register_reten_cnt_13_total, register_reten_cnt[13] as register_reten_cnt_13, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, register_reten_cnt[14] as register_reten_cnt_14, if(register_reten_cnt[15] is null, 0, register_reten_cnt[1]) as register_reten_cnt_15_total, register_reten_cnt[15] as register_reten_cnt_15, if(register_reten_cnt[16] is null, 0, register_reten_cnt[1]) as register_reten_cnt_16_total, register_reten_cnt[16] as register_reten_cnt_16, if(register_reten_cnt[17] is null, 0, register_reten_cnt[1]) as register_reten_cnt_17_total, register_reten_cnt[17] as register_reten_cnt_17, if(register_reten_cnt[18] is null, 0, register_reten_cnt[1]) as register_reten_cnt_18_total, register_reten_cnt[18] as register_reten_cnt_18, if(register_reten_cnt[19] is null, 0, register_reten_cnt[1]) as register_reten_cnt_19_total, register_reten_cnt[19] as register_reten_cnt_19, if(register_reten_cnt[20] is null, 0, register_reten_cnt[1]) as register_reten_cnt_20_total, register_reten_cnt[20] as register_reten_cnt_20, if(register_reten_cnt[21] is null, 0, register_reten_cnt[1]) as register_reten_cnt_21_total, register_reten_cnt[21] as register_reten_cnt_21, if(register_reten_cnt[22] is null, 0, register_reten_cnt[1]) as register_reten_cnt_22_total, register_reten_cnt[22] as register_reten_cnt_22, if(register_reten_cnt[23] is null, 0, register_reten_cnt[1]) as register_reten_cnt_23_total, register_reten_cnt[23] as register_reten_cnt_23, if(register_reten_cnt[24] is null, 0, register_reten_cnt[1]) as register_reten_cnt_24_total, register_reten_cnt[24] as register_reten_cnt_24, if(register_reten_cnt[25] is null, 0, register_reten_cnt[1]) as register_reten_cnt_25_total, register_reten_cnt[25] as register_reten_cnt_25, if(register_reten_cnt[26] is null, 0, register_reten_cnt[1]) as register_reten_cnt_26_total, register_reten_cnt[26] as register_reten_cnt_26, if(register_reten_cnt[27] is null, 0, register_reten_cnt[1]) as register_reten_cnt_27_total, register_reten_cnt[27] as register_reten_cnt_27, if(register_reten_cnt[28] is null, 0, register_reten_cnt[1]) as register_reten_cnt_28_total, register_reten_cnt[28] as register_reten_cnt_28, if(register_reten_cnt[29] is null, 0, register_reten_cnt[1]) as register_reten_cnt_29_total, register_reten_cnt[29] as register_reten_cnt_29, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[30] as register_reten_cnt_30, if(register_reten_cnt[31] is null, 0, register_reten_cnt[1]) as register_reten_cnt_31_total, register_reten_cnt[31] as register_reten_cnt_31, if(register_reten_cnt[32] is null, 0, register_reten_cnt[1]) as register_reten_cnt_32_total, register_reten_cnt[32] as register_reten_cnt_32, if(register_reten_cnt[33] is null, 0, register_reten_cnt[1]) as register_reten_cnt_33_total, register_reten_cnt[33] as register_reten_cnt_33, if(register_reten_cnt[34] is null, 0, register_reten_cnt[1]) as register_reten_cnt_34_total, register_reten_cnt[34] as register_reten_cnt_34, if(register_reten_cnt[35] is null, 0, register_reten_cnt[1]) as register_reten_cnt_35_total, register_reten_cnt[35] as register_reten_cnt_35, if(register_reten_cnt[36] is null, 0, register_reten_cnt[1]) as register_reten_cnt_36_total, register_reten_cnt[36] as register_reten_cnt_36, if(register_reten_cnt[37] is null, 0, register_reten_cnt[1]) as register_reten_cnt_37_total, register_reten_cnt[37] as register_reten_cnt_37, if(register_reten_cnt[38] is null, 0, register_reten_cnt[1]) as register_reten_cnt_38_total, register_reten_cnt[38] as register_reten_cnt_38, if(register_reten_cnt[39] is null, 0, register_reten_cnt[1]) as register_reten_cnt_39_total, register_reten_cnt[39] as register_reten_cnt_39, if(register_reten_cnt[40] is null, 0, register_reten_cnt[1]) as register_reten_cnt_40_total, register_reten_cnt[40] as register_reten_cnt_40, if(register_reten_cnt[41] is null, 0, register_reten_cnt[1]) as register_reten_cnt_41_total, register_reten_cnt[41] as register_reten_cnt_41, if(register_reten_cnt[42] is null, 0, register_reten_cnt[1]) as register_reten_cnt_42_total, register_reten_cnt[42] as register_reten_cnt_42, if(register_reten_cnt[43] is null, 0, register_reten_cnt[1]) as register_reten_cnt_43_total, register_reten_cnt[43] as register_reten_cnt_43, if(register_reten_cnt[44] is null, 0, register_reten_cnt[1]) as register_reten_cnt_44_total, register_reten_cnt[44] as register_reten_cnt_44, if(register_reten_cnt[45] is null, 0, register_reten_cnt[1]) as register_reten_cnt_45_total, register_reten_cnt[45] as register_reten_cnt_45, if(register_reten_cnt[46] is null, 0, register_reten_cnt[1]) as register_reten_cnt_46_total, register_reten_cnt[46] as register_reten_cnt_46, if(register_reten_cnt[47] is null, 0, register_reten_cnt[1]) as register_reten_cnt_47_total, register_reten_cnt[47] as register_reten_cnt_47, if(register_reten_cnt[48] is null, 0, register_reten_cnt[1]) as register_reten_cnt_48_total, register_reten_cnt[48] as register_reten_cnt_48, if(register_reten_cnt[49] is null, 0, register_reten_cnt[1]) as register_reten_cnt_49_total, register_reten_cnt[49] as register_reten_cnt_49, if(register_reten_cnt[50] is null, 0, register_reten_cnt[1]) as register_reten_cnt_50_total, register_reten_cnt[50] as register_reten_cnt_50, if(register_reten_cnt[51] is null, 0, register_reten_cnt[1]) as register_reten_cnt_51_total, register_reten_cnt[51] as register_reten_cnt_51, if(register_reten_cnt[52] is null, 0, register_reten_cnt[1]) as register_reten_cnt_52_total, register_reten_cnt[52] as register_reten_cnt_52, if(register_reten_cnt[53] is null, 0, register_reten_cnt[1]) as register_reten_cnt_53_total, register_reten_cnt[53] as register_reten_cnt_53, if(register_reten_cnt[54] is null, 0, register_reten_cnt[1]) as register_reten_cnt_54_total, register_reten_cnt[54] as register_reten_cnt_54, if(register_reten_cnt[55] is null, 0, register_reten_cnt[1]) as register_reten_cnt_55_total, register_reten_cnt[55] as register_reten_cnt_55, if(register_reten_cnt[56] is null, 0, register_reten_cnt[1]) as register_reten_cnt_56_total, register_reten_cnt[56] as register_reten_cnt_56, if(register_reten_cnt[57] is null, 0, register_reten_cnt[1]) as register_reten_cnt_57_total, register_reten_cnt[57] as register_reten_cnt_57, if(register_reten_cnt[58] is null, 0, register_reten_cnt[1]) as register_reten_cnt_58_total, register_reten_cnt[58] as register_reten_cnt_58, if(register_reten_cnt[59] is null, 0, register_reten_cnt[1]) as register_reten_cnt_59_total, register_reten_cnt[59] as register_reten_cnt_59, if(register_reten_cnt[60] is null, 0, register_reten_cnt[1]) as register_reten_cnt_60_total, register_reten_cnt[60] as register_reten_cnt_60, if(register_reten_cnt[61] is null, 0, register_reten_cnt[1]) as register_reten_cnt_61_total, register_reten_cnt[61] as register_reten_cnt_61, if(register_reten_cnt[62] is null, 0, register_reten_cnt[1]) as register_reten_cnt_62_total, register_reten_cnt[62] as register_reten_cnt_62, if(register_reten_cnt[63] is null, 0, register_reten_cnt[1]) as register_reten_cnt_63_total, register_reten_cnt[63] as register_reten_cnt_63, if(register_reten_cnt[64] is null, 0, register_reten_cnt[1]) as register_reten_cnt_64_total, register_reten_cnt[64] as register_reten_cnt_64, if(register_reten_cnt[65] is null, 0, register_reten_cnt[1]) as register_reten_cnt_65_total, register_reten_cnt[65] as register_reten_cnt_65, if(register_reten_cnt[66] is null, 0, register_reten_cnt[1]) as register_reten_cnt_66_total, register_reten_cnt[66] as register_reten_cnt_66, if(register_reten_cnt[67] is null, 0, register_reten_cnt[1]) as register_reten_cnt_67_total, register_reten_cnt[67] as register_reten_cnt_67, if(register_reten_cnt[68] is null, 0, register_reten_cnt[1]) as register_reten_cnt_68_total, register_reten_cnt[68] as register_reten_cnt_68, if(register_reten_cnt[69] is null, 0, register_reten_cnt[1]) as register_reten_cnt_69_total, register_reten_cnt[69] as register_reten_cnt_69, if(register_reten_cnt[70] is null, 0, register_reten_cnt[1]) as register_reten_cnt_70_total, register_reten_cnt[70] as register_reten_cnt_70, if(register_reten_cnt[71] is null, 0, register_reten_cnt[1]) as register_reten_cnt_71_total, register_reten_cnt[71] as register_reten_cnt_71, if(register_reten_cnt[72] is null, 0, register_reten_cnt[1]) as register_reten_cnt_72_total, register_reten_cnt[72] as register_reten_cnt_72, if(register_reten_cnt[73] is null, 0, register_reten_cnt[1]) as register_reten_cnt_73_total, register_reten_cnt[73] as register_reten_cnt_73, if(register_reten_cnt[74] is null, 0, register_reten_cnt[1]) as register_reten_cnt_74_total, register_reten_cnt[74] as register_reten_cnt_74, if(register_reten_cnt[75] is null, 0, register_reten_cnt[1]) as register_reten_cnt_75_total, register_reten_cnt[75] as register_reten_cnt_75, if(register_reten_cnt[76] is null, 0, register_reten_cnt[1]) as register_reten_cnt_76_total, register_reten_cnt[76] as register_reten_cnt_76, if(register_reten_cnt[77] is null, 0, register_reten_cnt[1]) as register_reten_cnt_77_total, register_reten_cnt[77] as register_reten_cnt_77, if(register_reten_cnt[78] is null, 0, register_reten_cnt[1]) as register_reten_cnt_78_total, register_reten_cnt[78] as register_reten_cnt_78, if(register_reten_cnt[79] is null, 0, register_reten_cnt[1]) as register_reten_cnt_79_total, register_reten_cnt[79] as register_reten_cnt_79, if(register_reten_cnt[80] is null, 0, register_reten_cnt[1]) as register_reten_cnt_80_total, register_reten_cnt[80] as register_reten_cnt_80, if(register_reten_cnt[81] is null, 0, register_reten_cnt[1]) as register_reten_cnt_81_total, register_reten_cnt[81] as register_reten_cnt_81, if(register_reten_cnt[82] is null, 0, register_reten_cnt[1]) as register_reten_cnt_82_total, register_reten_cnt[82] as register_reten_cnt_82, if(register_reten_cnt[83] is null, 0, register_reten_cnt[1]) as register_reten_cnt_83_total, register_reten_cnt[83] as register_reten_cnt_83, if(register_reten_cnt[84] is null, 0, register_reten_cnt[1]) as register_reten_cnt_84_total, register_reten_cnt[84] as register_reten_cnt_84, if(register_reten_cnt[85] is null, 0, register_reten_cnt[1]) as register_reten_cnt_85_total, register_reten_cnt[85] as register_reten_cnt_85, if(register_reten_cnt[86] is null, 0, register_reten_cnt[1]) as register_reten_cnt_86_total, register_reten_cnt[86] as register_reten_cnt_86, if(register_reten_cnt[87] is null, 0, register_reten_cnt[1]) as register_reten_cnt_87_total, register_reten_cnt[87] as register_reten_cnt_87, if(register_reten_cnt[88] is null, 0, register_reten_cnt[1]) as register_reten_cnt_88_total, register_reten_cnt[88] as register_reten_cnt_88, if(register_reten_cnt[89] is null, 0, register_reten_cnt[1]) as register_reten_cnt_89_total, register_reten_cnt[89] as register_reten_cnt_89, if(register_reten_cnt[90] is null, 0, register_reten_cnt[1]) as register_reten_cnt_90_total, register_reten_cnt[90] as register_reten_cnt_90, if(register_reten_cnt[91] is null, 0, register_reten_cnt[1]) as register_reten_cnt_91_total, register_reten_cnt[91] as register_reten_cnt_91, if(register_reten_cnt[92] is null, 0, register_reten_cnt[1]) as register_reten_cnt_92_total, register_reten_cnt[92] as register_reten_cnt_92, if(register_reten_cnt[93] is null, 0, register_reten_cnt[1]) as register_reten_cnt_93_total, register_reten_cnt[93] as register_reten_cnt_93, if(register_reten_cnt[94] is null, 0, register_reten_cnt[1]) as register_reten_cnt_94_total, register_reten_cnt[94] as register_reten_cnt_94, if(register_reten_cnt[95] is null, 0, register_reten_cnt[1]) as register_reten_cnt_95_total, register_reten_cnt[95] as register_reten_cnt_95, if(register_reten_cnt[96] is null, 0, register_reten_cnt[1]) as register_reten_cnt_96_total, register_reten_cnt[96] as register_reten_cnt_96, if(register_reten_cnt[97] is null, 0, register_reten_cnt[1]) as register_reten_cnt_97_total, register_reten_cnt[97] as register_reten_cnt_97, if(register_reten_cnt[98] is null, 0, register_reten_cnt[1]) as register_reten_cnt_98_total, register_reten_cnt[98] as register_reten_cnt_98, if(register_reten_cnt[99] is null, 0, register_reten_cnt[1]) as register_reten_cnt_99_total, register_reten_cnt[99] as register_reten_cnt_99, if(register_reten_cnt[100] is null, 0, register_reten_cnt[1]) as register_reten_cnt_100_total, register_reten_cnt[100] as register_reten_cnt_100, if(register_reten_cnt[101] is null, 0, register_reten_cnt[1]) as register_reten_cnt_101_total, register_reten_cnt[101] as register_reten_cnt_101, if(register_reten_cnt[102] is null, 0, register_reten_cnt[1]) as register_reten_cnt_102_total, register_reten_cnt[102] as register_reten_cnt_102, if(register_reten_cnt[103] is null, 0, register_reten_cnt[1]) as register_reten_cnt_103_total, register_reten_cnt[103] as register_reten_cnt_103, if(register_reten_cnt[104] is null, 0, register_reten_cnt[1]) as register_reten_cnt_104_total, register_reten_cnt[104] as register_reten_cnt_104, if(register_reten_cnt[105] is null, 0, register_reten_cnt[1]) as register_reten_cnt_105_total, register_reten_cnt[105] as register_reten_cnt_105, if(register_reten_cnt[106] is null, 0, register_reten_cnt[1]) as register_reten_cnt_106_total, register_reten_cnt[106] as register_reten_cnt_106, if(register_reten_cnt[107] is null, 0, register_reten_cnt[1]) as register_reten_cnt_107_total, register_reten_cnt[107] as register_reten_cnt_107, if(register_reten_cnt[108] is null, 0, register_reten_cnt[1]) as register_reten_cnt_108_total, register_reten_cnt[108] as register_reten_cnt_108, if(register_reten_cnt[109] is null, 0, register_reten_cnt[1]) as register_reten_cnt_109_total, register_reten_cnt[109] as register_reten_cnt_109, if(register_reten_cnt[110] is null, 0, register_reten_cnt[1]) as register_reten_cnt_110_total, register_reten_cnt[110] as register_reten_cnt_110, if(register_reten_cnt[111] is null, 0, register_reten_cnt[1]) as register_reten_cnt_111_total, register_reten_cnt[111] as register_reten_cnt_111, if(register_reten_cnt[112] is null, 0, register_reten_cnt[1]) as register_reten_cnt_112_total, register_reten_cnt[112] as register_reten_cnt_112, if(register_reten_cnt[113] is null, 0, register_reten_cnt[1]) as register_reten_cnt_113_total, register_reten_cnt[113] as register_reten_cnt_113, if(register_reten_cnt[114] is null, 0, register_reten_cnt[1]) as register_reten_cnt_114_total, register_reten_cnt[114] as register_reten_cnt_114, if(register_reten_cnt[115] is null, 0, register_reten_cnt[1]) as register_reten_cnt_115_total, register_reten_cnt[115] as register_reten_cnt_115, if(register_reten_cnt[116] is null, 0, register_reten_cnt[1]) as register_reten_cnt_116_total, register_reten_cnt[116] as register_reten_cnt_116, if(register_reten_cnt[117] is null, 0, register_reten_cnt[1]) as register_reten_cnt_117_total, register_reten_cnt[117] as register_reten_cnt_117, if(register_reten_cnt[118] is null, 0, register_reten_cnt[1]) as register_reten_cnt_118_total, register_reten_cnt[118] as register_reten_cnt_118, if(register_reten_cnt[119] is null, 0, register_reten_cnt[1]) as register_reten_cnt_119_total, register_reten_cnt[119] as register_reten_cnt_119, if(register_reten_cnt[120] is null, 0, register_reten_cnt[1]) as register_reten_cnt_120_total, register_reten_cnt[120] as register_reten_cnt_120, if(register_reten_cnt[121] is null, 0, register_reten_cnt[1]) as register_reten_cnt_121_total, register_reten_cnt[121] as register_reten_cnt_121, if(register_reten_cnt[122] is null, 0, register_reten_cnt[1]) as register_reten_cnt_122_total, register_reten_cnt[122] as register_reten_cnt_122, if(register_reten_cnt[123] is null, 0, register_reten_cnt[1]) as register_reten_cnt_123_total, register_reten_cnt[123] as register_reten_cnt_123, if(register_reten_cnt[124] is null, 0, register_reten_cnt[1]) as register_reten_cnt_124_total, register_reten_cnt[124] as register_reten_cnt_124, if(register_reten_cnt[125] is null, 0, register_reten_cnt[1]) as register_reten_cnt_125_total, register_reten_cnt[125] as register_reten_cnt_125, if(register_reten_cnt[126] is null, 0, register_reten_cnt[1]) as register_reten_cnt_126_total, register_reten_cnt[126] as register_reten_cnt_126, if(register_reten_cnt[127] is null, 0, register_reten_cnt[1]) as register_reten_cnt_127_total, register_reten_cnt[127] as register_reten_cnt_127, if(register_reten_cnt[128] is null, 0, register_reten_cnt[1]) as register_reten_cnt_128_total, register_reten_cnt[128] as register_reten_cnt_128, if(register_reten_cnt[129] is null, 0, register_reten_cnt[1]) as register_reten_cnt_129_total, register_reten_cnt[129] as register_reten_cnt_129, if(register_reten_cnt[130] is null, 0, register_reten_cnt[1]) as register_reten_cnt_130_total, register_reten_cnt[130] as register_reten_cnt_130, if(register_reten_cnt[131] is null, 0, register_reten_cnt[1]) as register_reten_cnt_131_total, register_reten_cnt[131] as register_reten_cnt_131, if(register_reten_cnt[132] is null, 0, register_reten_cnt[1]) as register_reten_cnt_132_total, register_reten_cnt[132] as register_reten_cnt_132, if(register_reten_cnt[133] is null, 0, register_reten_cnt[1]) as register_reten_cnt_133_total, register_reten_cnt[133] as register_reten_cnt_133, if(register_reten_cnt[134] is null, 0, register_reten_cnt[1]) as register_reten_cnt_134_total, register_reten_cnt[134] as register_reten_cnt_134, if(register_reten_cnt[135] is null, 0, register_reten_cnt[1]) as register_reten_cnt_135_total, register_reten_cnt[135] as register_reten_cnt_135, if(register_reten_cnt[136] is null, 0, register_reten_cnt[1]) as register_reten_cnt_136_total, register_reten_cnt[136] as register_reten_cnt_136, if(register_reten_cnt[137] is null, 0, register_reten_cnt[1]) as register_reten_cnt_137_total, register_reten_cnt[137] as register_reten_cnt_137, if(register_reten_cnt[138] is null, 0, register_reten_cnt[1]) as register_reten_cnt_138_total, register_reten_cnt[138] as register_reten_cnt_138, if(register_reten_cnt[139] is null, 0, register_reten_cnt[1]) as register_reten_cnt_139_total, register_reten_cnt[139] as register_reten_cnt_139, if(register_reten_cnt[140] is null, 0, register_reten_cnt[1]) as register_reten_cnt_140_total, register_reten_cnt[140] as register_reten_cnt_140, if(register_reten_cnt[141] is null, 0, register_reten_cnt[1]) as register_reten_cnt_141_total, register_reten_cnt[141] as register_reten_cnt_141, if(register_reten_cnt[142] is null, 0, register_reten_cnt[1]) as register_reten_cnt_142_total, register_reten_cnt[142] as register_reten_cnt_142, if(register_reten_cnt[143] is null, 0, register_reten_cnt[1]) as register_reten_cnt_143_total, register_reten_cnt[143] as register_reten_cnt_143, if(register_reten_cnt[144] is null, 0, register_reten_cnt[1]) as register_reten_cnt_144_total, register_reten_cnt[144] as register_reten_cnt_144, if(register_reten_cnt[145] is null, 0, register_reten_cnt[1]) as register_reten_cnt_145_total, register_reten_cnt[145] as register_reten_cnt_145, if(register_reten_cnt[146] is null, 0, register_reten_cnt[1]) as register_reten_cnt_146_total, register_reten_cnt[146] as register_reten_cnt_146, if(register_reten_cnt[147] is null, 0, register_reten_cnt[1]) as register_reten_cnt_147_total, register_reten_cnt[147] as register_reten_cnt_147, if(register_reten_cnt[148] is null, 0, register_reten_cnt[1]) as register_reten_cnt_148_total, register_reten_cnt[148] as register_reten_cnt_148, if(register_reten_cnt[149] is null, 0, register_reten_cnt[1]) as register_reten_cnt_149_total, register_reten_cnt[149] as register_reten_cnt_149, if(register_reten_cnt[150] is null, 0, register_reten_cnt[1]) as register_reten_cnt_150_total, register_reten_cnt[150] as register_reten_cnt_150, if(register_reten_cnt[151] is null, 0, register_reten_cnt[1]) as register_reten_cnt_151_total, register_reten_cnt[151] as register_reten_cnt_151, if(register_reten_cnt[152] is null, 0, register_reten_cnt[1]) as register_reten_cnt_152_total, register_reten_cnt[152] as register_reten_cnt_152, if(register_reten_cnt[153] is null, 0, register_reten_cnt[1]) as register_reten_cnt_153_total, register_reten_cnt[153] as register_reten_cnt_153, if(register_reten_cnt[154] is null, 0, register_reten_cnt[1]) as register_reten_cnt_154_total, register_reten_cnt[154] as register_reten_cnt_154, if(register_reten_cnt[155] is null, 0, register_reten_cnt[1]) as register_reten_cnt_155_total, register_reten_cnt[155] as register_reten_cnt_155, if(register_reten_cnt[156] is null, 0, register_reten_cnt[1]) as register_reten_cnt_156_total, register_reten_cnt[156] as register_reten_cnt_156, if(register_reten_cnt[157] is null, 0, register_reten_cnt[1]) as register_reten_cnt_157_total, register_reten_cnt[157] as register_reten_cnt_157, if(register_reten_cnt[158] is null, 0, register_reten_cnt[1]) as register_reten_cnt_158_total, register_reten_cnt[158] as register_reten_cnt_158, if(register_reten_cnt[159] is null, 0, register_reten_cnt[1]) as register_reten_cnt_159_total, register_reten_cnt[159] as register_reten_cnt_159, if(register_reten_cnt[160] is null, 0, register_reten_cnt[1]) as register_reten_cnt_160_total, register_reten_cnt[160] as register_reten_cnt_160, if(register_reten_cnt[161] is null, 0, register_reten_cnt[1]) as register_reten_cnt_161_total, register_reten_cnt[161] as register_reten_cnt_161, if(register_reten_cnt[162] is null, 0, register_reten_cnt[1]) as register_reten_cnt_162_total, register_reten_cnt[162] as register_reten_cnt_162, if(register_reten_cnt[163] is null, 0, register_reten_cnt[1]) as register_reten_cnt_163_total, register_reten_cnt[163] as register_reten_cnt_163, if(register_reten_cnt[164] is null, 0, register_reten_cnt[1]) as register_reten_cnt_164_total, register_reten_cnt[164] as register_reten_cnt_164, if(register_reten_cnt[165] is null, 0, register_reten_cnt[1]) as register_reten_cnt_165_total, register_reten_cnt[165] as register_reten_cnt_165, if(register_reten_cnt[166] is null, 0, register_reten_cnt[1]) as register_reten_cnt_166_total, register_reten_cnt[166] as register_reten_cnt_166, if(register_reten_cnt[167] is null, 0, register_reten_cnt[1]) as register_reten_cnt_167_total, register_reten_cnt[167] as register_reten_cnt_167, if(register_reten_cnt[168] is null, 0, register_reten_cnt[1]) as register_reten_cnt_168_total, register_reten_cnt[168] as register_reten_cnt_168, if(register_reten_cnt[169] is null, 0, register_reten_cnt[1]) as register_reten_cnt_169_total, register_reten_cnt[169] as register_reten_cnt_169, if(register_reten_cnt[170] is null, 0, register_reten_cnt[1]) as register_reten_cnt_170_total, register_reten_cnt[170] as register_reten_cnt_170, if(register_reten_cnt[171] is null, 0, register_reten_cnt[1]) as register_reten_cnt_171_total, register_reten_cnt[171] as register_reten_cnt_171, if(register_reten_cnt[172] is null, 0, register_reten_cnt[1]) as register_reten_cnt_172_total, register_reten_cnt[172] as register_reten_cnt_172, if(register_reten_cnt[173] is null, 0, register_reten_cnt[1]) as register_reten_cnt_173_total, register_reten_cnt[173] as register_reten_cnt_173, if(register_reten_cnt[174] is null, 0, register_reten_cnt[1]) as register_reten_cnt_174_total, register_reten_cnt[174] as register_reten_cnt_174, if(register_reten_cnt[175] is null, 0, register_reten_cnt[1]) as register_reten_cnt_175_total, register_reten_cnt[175] as register_reten_cnt_175, if(register_reten_cnt[176] is null, 0, register_reten_cnt[1]) as register_reten_cnt_176_total, register_reten_cnt[176] as register_reten_cnt_176, if(register_reten_cnt[177] is null, 0, register_reten_cnt[1]) as register_reten_cnt_177_total, register_reten_cnt[177] as register_reten_cnt_177, if(register_reten_cnt[178] is null, 0, register_reten_cnt[1]) as register_reten_cnt_178_total, register_reten_cnt[178] as register_reten_cnt_178, if(register_reten_cnt[179] is null, 0, register_reten_cnt[1]) as register_reten_cnt_179_total, register_reten_cnt[179] as register_reten_cnt_179, if(register_reten_cnt[180] is null, 0, register_reten_cnt[1]) as register_reten_cnt_180_total, register_reten_cnt[180] as register_reten_cnt_180, if(register_reten_cnt[181] is null, 0, register_reten_cnt[1]) as register_reten_cnt_210_total, register_reten_cnt[181] as register_reten_cnt_210, if(register_reten_cnt[182] is null, 0, register_reten_cnt[1]) as register_reten_cnt_240_total, register_reten_cnt[182] as register_reten_cnt_240, if(register_reten_cnt[183] is null, 0, register_reten_cnt[1]) as register_reten_cnt_270_total, register_reten_cnt[183] as register_reten_cnt_270, if(register_reten_cnt[184] is null, 0, register_reten_cnt[1]) as register_reten_cnt_300_total, register_reten_cnt[184] as register_reten_cnt_300, if(register_reten_cnt[185] is null, 0, register_reten_cnt[1]) as register_reten_cnt_330_total, register_reten_cnt[185] as register_reten_cnt_330, if(register_reten_cnt[186] is null, 0, register_reten_cnt[1]) as register_reten_cnt_360_total, register_reten_cnt[186] as register_reten_cnt_360 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300258",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存ltv(1-180360)",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, register_reten_cnt[1] as register_reten_cnt_1, register_charge_amt[1] as register_charge_amt_1, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[3] as register_charge_amt_3, register_charge_amt[4] as register_charge_amt_4, register_charge_amt[5] as register_charge_amt_5, register_charge_amt[6] as register_charge_amt_6, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[8] as register_charge_amt_8, register_charge_amt[9] as register_charge_amt_9, register_charge_amt[10] as register_charge_amt_10, register_charge_amt[11] as register_charge_amt_11, register_charge_amt[12] as register_charge_amt_12, register_charge_amt[13] as register_charge_amt_13, register_charge_amt[14] as register_charge_amt_14, register_charge_amt[15] as register_charge_amt_15, register_charge_amt[16] as register_charge_amt_16, register_charge_amt[17] as register_charge_amt_17, register_charge_amt[18] as register_charge_amt_18, register_charge_amt[19] as register_charge_amt_19, register_charge_amt[20] as register_charge_amt_20, register_charge_amt[21] as register_charge_amt_21, register_charge_amt[22] as register_charge_amt_22, register_charge_amt[23] as register_charge_amt_23, register_charge_amt[24] as register_charge_amt_24, register_charge_amt[25] as register_charge_amt_25, register_charge_amt[26] as register_charge_amt_26, register_charge_amt[27] as register_charge_amt_27, register_charge_amt[28] as register_charge_amt_28, register_charge_amt[29] as register_charge_amt_29, register_charge_amt[30] as register_charge_amt_30, register_charge_amt[31] as register_charge_amt_31, register_charge_amt[32] as register_charge_amt_32, register_charge_amt[33] as register_charge_amt_33, register_charge_amt[34] as register_charge_amt_34, register_charge_amt[35] as register_charge_amt_35, register_charge_amt[36] as register_charge_amt_36, register_charge_amt[37] as register_charge_amt_37, register_charge_amt[38] as register_charge_amt_38, register_charge_amt[39] as register_charge_amt_39, register_charge_amt[40] as register_charge_amt_40, register_charge_amt[41] as register_charge_amt_41, register_charge_amt[42] as register_charge_amt_42, register_charge_amt[43] as register_charge_amt_43, register_charge_amt[44] as register_charge_amt_44, register_charge_amt[45] as register_charge_amt_45, register_charge_amt[46] as register_charge_amt_46, register_charge_amt[47] as register_charge_amt_47, register_charge_amt[48] as register_charge_amt_48, register_charge_amt[49] as register_charge_amt_49, register_charge_amt[50] as register_charge_amt_50, register_charge_amt[51] as register_charge_amt_51, register_charge_amt[52] as register_charge_amt_52, register_charge_amt[53] as register_charge_amt_53, register_charge_amt[54] as register_charge_amt_54, register_charge_amt[55] as register_charge_amt_55, register_charge_amt[56] as register_charge_amt_56, register_charge_amt[57] as register_charge_amt_57, register_charge_amt[58] as register_charge_amt_58, register_charge_amt[59] as register_charge_amt_59, register_charge_amt[60] as register_charge_amt_60, register_charge_amt[61] as register_charge_amt_61, register_charge_amt[62] as register_charge_amt_62, register_charge_amt[63] as register_charge_amt_63, register_charge_amt[64] as register_charge_amt_64, register_charge_amt[65] as register_charge_amt_65, register_charge_amt[66] as register_charge_amt_66, register_charge_amt[67] as register_charge_amt_67, register_charge_amt[68] as register_charge_amt_68, register_charge_amt[69] as register_charge_amt_69, register_charge_amt[70] as register_charge_amt_70, register_charge_amt[71] as register_charge_amt_71, register_charge_amt[72] as register_charge_amt_72, register_charge_amt[73] as register_charge_amt_73, register_charge_amt[74] as register_charge_amt_74, register_charge_amt[75] as register_charge_amt_75, register_charge_amt[76] as register_charge_amt_76, register_charge_amt[77] as register_charge_amt_77, register_charge_amt[78] as register_charge_amt_78, register_charge_amt[79] as register_charge_amt_79, register_charge_amt[80] as register_charge_amt_80, register_charge_amt[81] as register_charge_amt_81, register_charge_amt[82] as register_charge_amt_82, register_charge_amt[83] as register_charge_amt_83, register_charge_amt[84] as register_charge_amt_84, register_charge_amt[85] as register_charge_amt_85, register_charge_amt[86] as register_charge_amt_86, register_charge_amt[87] as register_charge_amt_87, register_charge_amt[88] as register_charge_amt_88, register_charge_amt[89] as register_charge_amt_89, register_charge_amt[90] as register_charge_amt_90, register_charge_amt[91] as register_charge_amt_91, register_charge_amt[92] as register_charge_amt_92, register_charge_amt[93] as register_charge_amt_93, register_charge_amt[94] as register_charge_amt_94, register_charge_amt[95] as register_charge_amt_95, register_charge_amt[96] as register_charge_amt_96, register_charge_amt[97] as register_charge_amt_97, register_charge_amt[98] as register_charge_amt_98, register_charge_amt[99] as register_charge_amt_99, register_charge_amt[100] as register_charge_amt_100, register_charge_amt[101] as register_charge_amt_101, register_charge_amt[102] as register_charge_amt_102, register_charge_amt[103] as register_charge_amt_103, register_charge_amt[104] as register_charge_amt_104, register_charge_amt[105] as register_charge_amt_105, register_charge_amt[106] as register_charge_amt_106, register_charge_amt[107] as register_charge_amt_107, register_charge_amt[108] as register_charge_amt_108, register_charge_amt[109] as register_charge_amt_109, register_charge_amt[110] as register_charge_amt_110, register_charge_amt[111] as register_charge_amt_111, register_charge_amt[112] as register_charge_amt_112, register_charge_amt[113] as register_charge_amt_113, register_charge_amt[114] as register_charge_amt_114, register_charge_amt[115] as register_charge_amt_115, register_charge_amt[116] as register_charge_amt_116, register_charge_amt[117] as register_charge_amt_117, register_charge_amt[118] as register_charge_amt_118, register_charge_amt[119] as register_charge_amt_119, register_charge_amt[120] as register_charge_amt_120, register_charge_amt[121] as register_charge_amt_121, register_charge_amt[122] as register_charge_amt_122, register_charge_amt[123] as register_charge_amt_123, register_charge_amt[124] as register_charge_amt_124, register_charge_amt[125] as register_charge_amt_125, register_charge_amt[126] as register_charge_amt_126, register_charge_amt[127] as register_charge_amt_127, register_charge_amt[128] as register_charge_amt_128, register_charge_amt[129] as register_charge_amt_129, register_charge_amt[130] as register_charge_amt_130, register_charge_amt[131] as register_charge_amt_131, register_charge_amt[132] as register_charge_amt_132, register_charge_amt[133] as register_charge_amt_133, register_charge_amt[134] as register_charge_amt_134, register_charge_amt[135] as register_charge_amt_135, register_charge_amt[136] as register_charge_amt_136, register_charge_amt[137] as register_charge_amt_137, register_charge_amt[138] as register_charge_amt_138, register_charge_amt[139] as register_charge_amt_139, register_charge_amt[140] as register_charge_amt_140, register_charge_amt[141] as register_charge_amt_141, register_charge_amt[142] as register_charge_amt_142, register_charge_amt[143] as register_charge_amt_143, register_charge_amt[144] as register_charge_amt_144, register_charge_amt[145] as register_charge_amt_145, register_charge_amt[146] as register_charge_amt_146, register_charge_amt[147] as register_charge_amt_147, register_charge_amt[148] as register_charge_amt_148, register_charge_amt[149] as register_charge_amt_149, register_charge_amt[150] as register_charge_amt_150, register_charge_amt[151] as register_charge_amt_151, register_charge_amt[152] as register_charge_amt_152, register_charge_amt[153] as register_charge_amt_153, register_charge_amt[154] as register_charge_amt_154, register_charge_amt[155] as register_charge_amt_155, register_charge_amt[156] as register_charge_amt_156, register_charge_amt[157] as register_charge_amt_157, register_charge_amt[158] as register_charge_amt_158, register_charge_amt[159] as register_charge_amt_159, register_charge_amt[160] as register_charge_amt_160, register_charge_amt[161] as register_charge_amt_161, register_charge_amt[162] as register_charge_amt_162, register_charge_amt[163] as register_charge_amt_163, register_charge_amt[164] as register_charge_amt_164, register_charge_amt[165] as register_charge_amt_165, register_charge_amt[166] as register_charge_amt_166, register_charge_amt[167] as register_charge_amt_167, register_charge_amt[168] as register_charge_amt_168, register_charge_amt[169] as register_charge_amt_169, register_charge_amt[170] as register_charge_amt_170, register_charge_amt[171] as register_charge_amt_171, register_charge_amt[172] as register_charge_amt_172, register_charge_amt[173] as register_charge_amt_173, register_charge_amt[174] as register_charge_amt_174, register_charge_amt[175] as register_charge_amt_175, register_charge_amt[176] as register_charge_amt_176, register_charge_amt[177] as register_charge_amt_177, register_charge_amt[178] as register_charge_amt_178, register_charge_amt[179] as register_charge_amt_179, register_charge_amt[180] as register_charge_amt_180, register_charge_amt[186] as register_charge_amt_360, if(register_charge_amt[1] is null, 0, register_reten_cnt[1]) as register_reten_cnt_1_total, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_charge_amt[3] is null, 0, register_reten_cnt[1]) as register_reten_cnt_3_total, if(register_charge_amt[4] is null, 0, register_reten_cnt[1]) as register_reten_cnt_4_total, if(register_charge_amt[5] is null, 0, register_reten_cnt[1]) as register_reten_cnt_5_total, if(register_charge_amt[6] is null, 0, register_reten_cnt[1]) as register_reten_cnt_6_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_charge_amt[8] is null, 0, register_reten_cnt[1]) as register_reten_cnt_8_total, if(register_charge_amt[9] is null, 0, register_reten_cnt[1]) as register_reten_cnt_9_total, if(register_charge_amt[10] is null, 0, register_reten_cnt[1]) as register_reten_cnt_10_total, if(register_charge_amt[11] is null, 0, register_reten_cnt[1]) as register_reten_cnt_11_total, if(register_charge_amt[12] is null, 0, register_reten_cnt[1]) as register_reten_cnt_12_total, if(register_charge_amt[13] is null, 0, register_reten_cnt[1]) as register_reten_cnt_13_total, if(register_charge_amt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_charge_amt[15] is null, 0, register_reten_cnt[1]) as register_reten_cnt_15_total, if(register_charge_amt[16] is null, 0, register_reten_cnt[1]) as register_reten_cnt_16_total, if(register_charge_amt[17] is null, 0, register_reten_cnt[1]) as register_reten_cnt_17_total, if(register_charge_amt[18] is null, 0, register_reten_cnt[1]) as register_reten_cnt_18_total, if(register_charge_amt[19] is null, 0, register_reten_cnt[1]) as register_reten_cnt_19_total, if(register_charge_amt[20] is null, 0, register_reten_cnt[1]) as register_reten_cnt_20_total, if(register_charge_amt[21] is null, 0, register_reten_cnt[1]) as register_reten_cnt_21_total, if(register_charge_amt[22] is null, 0, register_reten_cnt[1]) as register_reten_cnt_22_total, if(register_charge_amt[23] is null, 0, register_reten_cnt[1]) as register_reten_cnt_23_total, if(register_charge_amt[24] is null, 0, register_reten_cnt[1]) as register_reten_cnt_24_total, if(register_charge_amt[25] is null, 0, register_reten_cnt[1]) as register_reten_cnt_25_total, if(register_charge_amt[26] is null, 0, register_reten_cnt[1]) as register_reten_cnt_26_total, if(register_charge_amt[27] is null, 0, register_reten_cnt[1]) as register_reten_cnt_27_total, if(register_charge_amt[28] is null, 0, register_reten_cnt[1]) as register_reten_cnt_28_total, if(register_charge_amt[29] is null, 0, register_reten_cnt[1]) as register_reten_cnt_29_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, if(register_charge_amt[31] is null, 0, register_reten_cnt[1]) as register_reten_cnt_31_total, if(register_charge_amt[32] is null, 0, register_reten_cnt[1]) as register_reten_cnt_32_total, if(register_charge_amt[33] is null, 0, register_reten_cnt[1]) as register_reten_cnt_33_total, if(register_charge_amt[34] is null, 0, register_reten_cnt[1]) as register_reten_cnt_34_total, if(register_charge_amt[35] is null, 0, register_reten_cnt[1]) as register_reten_cnt_35_total, if(register_charge_amt[36] is null, 0, register_reten_cnt[1]) as register_reten_cnt_36_total, if(register_charge_amt[37] is null, 0, register_reten_cnt[1]) as register_reten_cnt_37_total, if(register_charge_amt[38] is null, 0, register_reten_cnt[1]) as register_reten_cnt_38_total, if(register_charge_amt[39] is null, 0, register_reten_cnt[1]) as register_reten_cnt_39_total, if(register_charge_amt[40] is null, 0, register_reten_cnt[1]) as register_reten_cnt_40_total, if(register_charge_amt[41] is null, 0, register_reten_cnt[1]) as register_reten_cnt_41_total, if(register_charge_amt[42] is null, 0, register_reten_cnt[1]) as register_reten_cnt_42_total, if(register_charge_amt[43] is null, 0, register_reten_cnt[1]) as register_reten_cnt_43_total, if(register_charge_amt[44] is null, 0, register_reten_cnt[1]) as register_reten_cnt_44_total, if(register_charge_amt[45] is null, 0, register_reten_cnt[1]) as register_reten_cnt_45_total, if(register_charge_amt[46] is null, 0, register_reten_cnt[1]) as register_reten_cnt_46_total, if(register_charge_amt[47] is null, 0, register_reten_cnt[1]) as register_reten_cnt_47_total, if(register_charge_amt[48] is null, 0, register_reten_cnt[1]) as register_reten_cnt_48_total, if(register_charge_amt[49] is null, 0, register_reten_cnt[1]) as register_reten_cnt_49_total, if(register_charge_amt[50] is null, 0, register_reten_cnt[1]) as register_reten_cnt_50_total, if(register_charge_amt[51] is null, 0, register_reten_cnt[1]) as register_reten_cnt_51_total, if(register_charge_amt[52] is null, 0, register_reten_cnt[1]) as register_reten_cnt_52_total, if(register_charge_amt[53] is null, 0, register_reten_cnt[1]) as register_reten_cnt_53_total, if(register_charge_amt[54] is null, 0, register_reten_cnt[1]) as register_reten_cnt_54_total, if(register_charge_amt[55] is null, 0, register_reten_cnt[1]) as register_reten_cnt_55_total, if(register_charge_amt[56] is null, 0, register_reten_cnt[1]) as register_reten_cnt_56_total, if(register_charge_amt[57] is null, 0, register_reten_cnt[1]) as register_reten_cnt_57_total, if(register_charge_amt[58] is null, 0, register_reten_cnt[1]) as register_reten_cnt_58_total, if(register_charge_amt[59] is null, 0, register_reten_cnt[1]) as register_reten_cnt_59_total, if(register_charge_amt[60] is null, 0, register_reten_cnt[1]) as register_reten_cnt_60_total, if(register_charge_amt[61] is null, 0, register_reten_cnt[1]) as register_reten_cnt_61_total, if(register_charge_amt[62] is null, 0, register_reten_cnt[1]) as register_reten_cnt_62_total, if(register_charge_amt[63] is null, 0, register_reten_cnt[1]) as register_reten_cnt_63_total, if(register_charge_amt[64] is null, 0, register_reten_cnt[1]) as register_reten_cnt_64_total, if(register_charge_amt[65] is null, 0, register_reten_cnt[1]) as register_reten_cnt_65_total, if(register_charge_amt[66] is null, 0, register_reten_cnt[1]) as register_reten_cnt_66_total, if(register_charge_amt[67] is null, 0, register_reten_cnt[1]) as register_reten_cnt_67_total, if(register_charge_amt[68] is null, 0, register_reten_cnt[1]) as register_reten_cnt_68_total, if(register_charge_amt[69] is null, 0, register_reten_cnt[1]) as register_reten_cnt_69_total, if(register_charge_amt[70] is null, 0, register_reten_cnt[1]) as register_reten_cnt_70_total, if(register_charge_amt[71] is null, 0, register_reten_cnt[1]) as register_reten_cnt_71_total, if(register_charge_amt[72] is null, 0, register_reten_cnt[1]) as register_reten_cnt_72_total, if(register_charge_amt[73] is null, 0, register_reten_cnt[1]) as register_reten_cnt_73_total, if(register_charge_amt[74] is null, 0, register_reten_cnt[1]) as register_reten_cnt_74_total, if(register_charge_amt[75] is null, 0, register_reten_cnt[1]) as register_reten_cnt_75_total, if(register_charge_amt[76] is null, 0, register_reten_cnt[1]) as register_reten_cnt_76_total, if(register_charge_amt[77] is null, 0, register_reten_cnt[1]) as register_reten_cnt_77_total, if(register_charge_amt[78] is null, 0, register_reten_cnt[1]) as register_reten_cnt_78_total, if(register_charge_amt[79] is null, 0, register_reten_cnt[1]) as register_reten_cnt_79_total, if(register_charge_amt[80] is null, 0, register_reten_cnt[1]) as register_reten_cnt_80_total, if(register_charge_amt[81] is null, 0, register_reten_cnt[1]) as register_reten_cnt_81_total, if(register_charge_amt[82] is null, 0, register_reten_cnt[1]) as register_reten_cnt_82_total, if(register_charge_amt[83] is null, 0, register_reten_cnt[1]) as register_reten_cnt_83_total, if(register_charge_amt[84] is null, 0, register_reten_cnt[1]) as register_reten_cnt_84_total, if(register_charge_amt[85] is null, 0, register_reten_cnt[1]) as register_reten_cnt_85_total, if(register_charge_amt[86] is null, 0, register_reten_cnt[1]) as register_reten_cnt_86_total, if(register_charge_amt[87] is null, 0, register_reten_cnt[1]) as register_reten_cnt_87_total, if(register_charge_amt[88] is null, 0, register_reten_cnt[1]) as register_reten_cnt_88_total, if(register_charge_amt[89] is null, 0, register_reten_cnt[1]) as register_reten_cnt_89_total, if(register_charge_amt[90] is null, 0, register_reten_cnt[1]) as register_reten_cnt_90_total, if(register_charge_amt[91] is null, 0, register_reten_cnt[1]) as register_reten_cnt_91_total, if(register_charge_amt[92] is null, 0, register_reten_cnt[1]) as register_reten_cnt_92_total, if(register_charge_amt[93] is null, 0, register_reten_cnt[1]) as register_reten_cnt_93_total, if(register_charge_amt[94] is null, 0, register_reten_cnt[1]) as register_reten_cnt_94_total, if(register_charge_amt[95] is null, 0, register_reten_cnt[1]) as register_reten_cnt_95_total, if(register_charge_amt[96] is null, 0, register_reten_cnt[1]) as register_reten_cnt_96_total, if(register_charge_amt[97] is null, 0, register_reten_cnt[1]) as register_reten_cnt_97_total, if(register_charge_amt[98] is null, 0, register_reten_cnt[1]) as register_reten_cnt_98_total, if(register_charge_amt[99] is null, 0, register_reten_cnt[1]) as register_reten_cnt_99_total, if(register_charge_amt[100] is null, 0, register_reten_cnt[1]) as register_reten_cnt_100_total, if(register_charge_amt[101] is null, 0, register_reten_cnt[1]) as register_reten_cnt_101_total, if(register_charge_amt[102] is null, 0, register_reten_cnt[1]) as register_reten_cnt_102_total, if(register_charge_amt[103] is null, 0, register_reten_cnt[1]) as register_reten_cnt_103_total, if(register_charge_amt[104] is null, 0, register_reten_cnt[1]) as register_reten_cnt_104_total, if(register_charge_amt[105] is null, 0, register_reten_cnt[1]) as register_reten_cnt_105_total, if(register_charge_amt[106] is null, 0, register_reten_cnt[1]) as register_reten_cnt_106_total, if(register_charge_amt[107] is null, 0, register_reten_cnt[1]) as register_reten_cnt_107_total, if(register_charge_amt[108] is null, 0, register_reten_cnt[1]) as register_reten_cnt_108_total, if(register_charge_amt[109] is null, 0, register_reten_cnt[1]) as register_reten_cnt_109_total, if(register_charge_amt[110] is null, 0, register_reten_cnt[1]) as register_reten_cnt_110_total, if(register_charge_amt[111] is null, 0, register_reten_cnt[1]) as register_reten_cnt_111_total, if(register_charge_amt[112] is null, 0, register_reten_cnt[1]) as register_reten_cnt_112_total, if(register_charge_amt[113] is null, 0, register_reten_cnt[1]) as register_reten_cnt_113_total, if(register_charge_amt[114] is null, 0, register_reten_cnt[1]) as register_reten_cnt_114_total, if(register_charge_amt[115] is null, 0, register_reten_cnt[1]) as register_reten_cnt_115_total, if(register_charge_amt[116] is null, 0, register_reten_cnt[1]) as register_reten_cnt_116_total, if(register_charge_amt[117] is null, 0, register_reten_cnt[1]) as register_reten_cnt_117_total, if(register_charge_amt[118] is null, 0, register_reten_cnt[1]) as register_reten_cnt_118_total, if(register_charge_amt[119] is null, 0, register_reten_cnt[1]) as register_reten_cnt_119_total, if(register_charge_amt[120] is null, 0, register_reten_cnt[1]) as register_reten_cnt_120_total, if(register_charge_amt[121] is null, 0, register_reten_cnt[1]) as register_reten_cnt_121_total, if(register_charge_amt[122] is null, 0, register_reten_cnt[1]) as register_reten_cnt_122_total, if(register_charge_amt[123] is null, 0, register_reten_cnt[1]) as register_reten_cnt_123_total, if(register_charge_amt[124] is null, 0, register_reten_cnt[1]) as register_reten_cnt_124_total, if(register_charge_amt[125] is null, 0, register_reten_cnt[1]) as register_reten_cnt_125_total, if(register_charge_amt[126] is null, 0, register_reten_cnt[1]) as register_reten_cnt_126_total, if(register_charge_amt[127] is null, 0, register_reten_cnt[1]) as register_reten_cnt_127_total, if(register_charge_amt[128] is null, 0, register_reten_cnt[1]) as register_reten_cnt_128_total, if(register_charge_amt[129] is null, 0, register_reten_cnt[1]) as register_reten_cnt_129_total, if(register_charge_amt[130] is null, 0, register_reten_cnt[1]) as register_reten_cnt_130_total, if(register_charge_amt[131] is null, 0, register_reten_cnt[1]) as register_reten_cnt_131_total, if(register_charge_amt[132] is null, 0, register_reten_cnt[1]) as register_reten_cnt_132_total, if(register_charge_amt[133] is null, 0, register_reten_cnt[1]) as register_reten_cnt_133_total, if(register_charge_amt[134] is null, 0, register_reten_cnt[1]) as register_reten_cnt_134_total, if(register_charge_amt[135] is null, 0, register_reten_cnt[1]) as register_reten_cnt_135_total, if(register_charge_amt[136] is null, 0, register_reten_cnt[1]) as register_reten_cnt_136_total, if(register_charge_amt[137] is null, 0, register_reten_cnt[1]) as register_reten_cnt_137_total, if(register_charge_amt[138] is null, 0, register_reten_cnt[1]) as register_reten_cnt_138_total, if(register_charge_amt[139] is null, 0, register_reten_cnt[1]) as register_reten_cnt_139_total, if(register_charge_amt[140] is null, 0, register_reten_cnt[1]) as register_reten_cnt_140_total, if(register_charge_amt[141] is null, 0, register_reten_cnt[1]) as register_reten_cnt_141_total, if(register_charge_amt[142] is null, 0, register_reten_cnt[1]) as register_reten_cnt_142_total, if(register_charge_amt[143] is null, 0, register_reten_cnt[1]) as register_reten_cnt_143_total, if(register_charge_amt[144] is null, 0, register_reten_cnt[1]) as register_reten_cnt_144_total, if(register_charge_amt[145] is null, 0, register_reten_cnt[1]) as register_reten_cnt_145_total, if(register_charge_amt[146] is null, 0, register_reten_cnt[1]) as register_reten_cnt_146_total, if(register_charge_amt[147] is null, 0, register_reten_cnt[1]) as register_reten_cnt_147_total, if(register_charge_amt[148] is null, 0, register_reten_cnt[1]) as register_reten_cnt_148_total, if(register_charge_amt[149] is null, 0, register_reten_cnt[1]) as register_reten_cnt_149_total, if(register_charge_amt[150] is null, 0, register_reten_cnt[1]) as register_reten_cnt_150_total, if(register_charge_amt[151] is null, 0, register_reten_cnt[1]) as register_reten_cnt_151_total, if(register_charge_amt[152] is null, 0, register_reten_cnt[1]) as register_reten_cnt_152_total, if(register_charge_amt[153] is null, 0, register_reten_cnt[1]) as register_reten_cnt_153_total, if(register_charge_amt[154] is null, 0, register_reten_cnt[1]) as register_reten_cnt_154_total, if(register_charge_amt[155] is null, 0, register_reten_cnt[1]) as register_reten_cnt_155_total, if(register_charge_amt[156] is null, 0, register_reten_cnt[1]) as register_reten_cnt_156_total, if(register_charge_amt[157] is null, 0, register_reten_cnt[1]) as register_reten_cnt_157_total, if(register_charge_amt[158] is null, 0, register_reten_cnt[1]) as register_reten_cnt_158_total, if(register_charge_amt[159] is null, 0, register_reten_cnt[1]) as register_reten_cnt_159_total, if(register_charge_amt[160] is null, 0, register_reten_cnt[1]) as register_reten_cnt_160_total, if(register_charge_amt[161] is null, 0, register_reten_cnt[1]) as register_reten_cnt_161_total, if(register_charge_amt[162] is null, 0, register_reten_cnt[1]) as register_reten_cnt_162_total, if(register_charge_amt[163] is null, 0, register_reten_cnt[1]) as register_reten_cnt_163_total, if(register_charge_amt[164] is null, 0, register_reten_cnt[1]) as register_reten_cnt_164_total, if(register_charge_amt[165] is null, 0, register_reten_cnt[1]) as register_reten_cnt_165_total, if(register_charge_amt[166] is null, 0, register_reten_cnt[1]) as register_reten_cnt_166_total, if(register_charge_amt[167] is null, 0, register_reten_cnt[1]) as register_reten_cnt_167_total, if(register_charge_amt[168] is null, 0, register_reten_cnt[1]) as register_reten_cnt_168_total, if(register_charge_amt[169] is null, 0, register_reten_cnt[1]) as register_reten_cnt_169_total, if(register_charge_amt[170] is null, 0, register_reten_cnt[1]) as register_reten_cnt_170_total, if(register_charge_amt[171] is null, 0, register_reten_cnt[1]) as register_reten_cnt_171_total, if(register_charge_amt[172] is null, 0, register_reten_cnt[1]) as register_reten_cnt_172_total, if(register_charge_amt[173] is null, 0, register_reten_cnt[1]) as register_reten_cnt_173_total, if(register_charge_amt[174] is null, 0, register_reten_cnt[1]) as register_reten_cnt_174_total, if(register_charge_amt[175] is null, 0, register_reten_cnt[1]) as register_reten_cnt_175_total, if(register_charge_amt[176] is null, 0, register_reten_cnt[1]) as register_reten_cnt_176_total, if(register_charge_amt[177] is null, 0, register_reten_cnt[1]) as register_reten_cnt_177_total, if(register_charge_amt[178] is null, 0, register_reten_cnt[1]) as register_reten_cnt_178_total, if(register_charge_amt[179] is null, 0, register_reten_cnt[1]) as register_reten_cnt_179_total, if(register_charge_amt[180] is null, 0, register_reten_cnt[1]) as register_reten_cnt_180_total, if(register_charge_amt[186] is null, 0, register_reten_cnt[1]) as register_reten_cnt_360_total from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300259",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${os} and ${channel} and ${network} and ${user_type} group by date_range ${pushdown_dims}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [
      "new_type",
      "install_label"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300260",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": " select logymd, max(online_num) as pcu, sum(online_num)/ 288 as acu from( select logymd, point, sum(online_num) as online_num from mt_ads.ads_decismart_online_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, point) as t group by logymd",
    "wide_table": "mt_ads.ads_decismart_online_di",
    "fact_tables": [
      "mt_ads.ads_decismart_online_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_online_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300261",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, network, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${user_type} and ${network}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "user_type",
      "network"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "network"
    ],
    "unused_variables": [
      "sub_channel"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300262",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存ltv",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, network, if(register_charge_amt[1] is null, 0, register_reten_cnt[1]) as register_charge_amt_1_total, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, register_charge_amt[1] as register_charge_amt_1, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[30] as register_charge_amt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network} and ${os} and ${channel} and ${user_type} ",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network",
      "os",
      "channel",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "network_group",
      "new_type",
      "install_label"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300263",
    "ds_schema": "ba",
    "set_name": "离线数据集指标卡-分区域卡牌PRO",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, region",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300264",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, a.country as country, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, region, country",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300265",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分操作系统",
    "set_type": "sql",
    "set_sql": "select logymd, os, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, os",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300266",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分渠道",
    "set_type": "sql",
    "set_sql": "select logymd, channel, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, channel",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300267",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分渠道",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( select logymd, channel, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, channel), ranked_channels AS( SELECT logymd, channel, avg(#{indicator}) AS #{indicator}, ROW_NUMBER() OVER(PARTITION BY logymd ORDER BY avg(#{indicator}) DESC) AS channel_rank FROM base_data GROUP BY logymd, channel) SELECT channel, logymd, #{indicator} FROM ranked_channels WHERE channel_rank <= 10 ORDER BY logymd, channel_rank",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300268",
    "ds_schema": "ba",
    "set_name": "离线数据集-注册天数统计",
    "set_type": "sql",
    "set_sql": "select logymd, register_reten_cnt, online_dur_arr, pay_amt_arr, register_charge_amt, pay_cnt_arr, pay_cnt_total_arr from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network} and ${os} and ${channel} and ${user_type}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network",
      "os",
      "channel",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "network_group",
      "new_type",
      "install_label"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300269",
    "ds_schema": "ba",
    "set_name": "离线数据集-ltv",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, network, register_reten_cnt, if(register_charge_amt[1] is null, 0, register_reten_cnt[1]) as register_charge_amt_1_total, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, if(register_charge_amt[3] is null, 0, register_reten_cnt[1]) as register_charge_amt_3_total, if(register_charge_amt[4] is null, 0, register_reten_cnt[1]) as register_charge_amt_4_total, if(register_charge_amt[5] is null, 0, register_reten_cnt[1]) as register_charge_amt_5_total, if(register_charge_amt[6] is null, 0, register_reten_cnt[1]) as register_charge_amt_6_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, if(register_charge_amt[8] is null, 0, register_reten_cnt[1]) as register_charge_amt_8_total, if(register_charge_amt[9] is null, 0, register_reten_cnt[1]) as register_charge_amt_9_total, if(register_charge_amt[10] is null, 0, register_reten_cnt[1]) as register_charge_amt_10_total, if(register_charge_amt[11] is null, 0, register_reten_cnt[1]) as register_charge_amt_11_total, if(register_charge_amt[12] is null, 0, register_reten_cnt[1]) as register_charge_amt_12_total, if(register_charge_amt[13] is null, 0, register_reten_cnt[1]) as register_charge_amt_13_total, if(register_charge_amt[14] is null, 0, register_reten_cnt[1]) as register_charge_amt_14_total, if(register_charge_amt[15] is null, 0, register_reten_cnt[1]) as register_charge_amt_15_total, if(register_charge_amt[16] is null, 0, register_reten_cnt[1]) as register_charge_amt_16_total, if(register_charge_amt[17] is null, 0, register_reten_cnt[1]) as register_charge_amt_17_total, if(register_charge_amt[18] is null, 0, register_reten_cnt[1]) as register_charge_amt_18_total, if(register_charge_amt[19] is null, 0, register_reten_cnt[1]) as register_charge_amt_19_total, if(register_charge_amt[20] is null, 0, register_reten_cnt[1]) as register_charge_amt_20_total, if(register_charge_amt[21] is null, 0, register_reten_cnt[1]) as register_charge_amt_21_total, if(register_charge_amt[22] is null, 0, register_reten_cnt[1]) as register_charge_amt_22_total, if(register_charge_amt[23] is null, 0, register_reten_cnt[1]) as register_charge_amt_23_total, if(register_charge_amt[24] is null, 0, register_reten_cnt[1]) as register_charge_amt_24_total, if(register_charge_amt[25] is null, 0, register_reten_cnt[1]) as register_charge_amt_25_total, if(register_charge_amt[26] is null, 0, register_reten_cnt[1]) as register_charge_amt_26_total, if(register_charge_amt[27] is null, 0, register_reten_cnt[1]) as register_charge_amt_27_total, if(register_charge_amt[28] is null, 0, register_reten_cnt[1]) as register_charge_amt_28_total, if(register_charge_amt[29] is null, 0, register_reten_cnt[1]) as register_charge_amt_29_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, if(register_charge_amt[31] is null, 0, register_reten_cnt[1]) as register_charge_amt_31_total, if(register_charge_amt[32] is null, 0, register_reten_cnt[1]) as register_charge_amt_32_total, if(register_charge_amt[33] is null, 0, register_reten_cnt[1]) as register_charge_amt_33_total, if(register_charge_amt[34] is null, 0, register_reten_cnt[1]) as register_charge_amt_34_total, if(register_charge_amt[35] is null, 0, register_reten_cnt[1]) as register_charge_amt_35_total, if(register_charge_amt[36] is null, 0, register_reten_cnt[1]) as register_charge_amt_36_total, if(register_charge_amt[37] is null, 0, register_reten_cnt[1]) as register_charge_amt_37_total, if(register_charge_amt[38] is null, 0, register_reten_cnt[1]) as register_charge_amt_38_total, if(register_charge_amt[39] is null, 0, register_reten_cnt[1]) as register_charge_amt_39_total, if(register_charge_amt[40] is null, 0, register_reten_cnt[1]) as register_charge_amt_40_total, if(register_charge_amt[41] is null, 0, register_reten_cnt[1]) as register_charge_amt_41_total, if(register_charge_amt[42] is null, 0, register_reten_cnt[1]) as register_charge_amt_42_total, if(register_charge_amt[43] is null, 0, register_reten_cnt[1]) as register_charge_amt_43_total, if(register_charge_amt[44] is null, 0, register_reten_cnt[1]) as register_charge_amt_44_total, if(register_charge_amt[45] is null, 0, register_reten_cnt[1]) as register_charge_amt_45_total, if(register_charge_amt[46] is null, 0, register_reten_cnt[1]) as register_charge_amt_46_total, if(register_charge_amt[47] is null, 0, register_reten_cnt[1]) as register_charge_amt_47_total, if(register_charge_amt[48] is null, 0, register_reten_cnt[1]) as register_charge_amt_48_total, if(register_charge_amt[49] is null, 0, register_reten_cnt[1]) as register_charge_amt_49_total, if(register_charge_amt[50] is null, 0, register_reten_cnt[1]) as register_charge_amt_50_total, if(register_charge_amt[51] is null, 0, register_reten_cnt[1]) as register_charge_amt_51_total, if(register_charge_amt[52] is null, 0, register_reten_cnt[1]) as register_charge_amt_52_total, if(register_charge_amt[53] is null, 0, register_reten_cnt[1]) as register_charge_amt_53_total, if(register_charge_amt[54] is null, 0, register_reten_cnt[1]) as register_charge_amt_54_total, if(register_charge_amt[55] is null, 0, register_reten_cnt[1]) as register_charge_amt_55_total, if(register_charge_amt[56] is null, 0, register_reten_cnt[1]) as register_charge_amt_56_total, if(register_charge_amt[57] is null, 0, register_reten_cnt[1]) as register_charge_amt_57_total, if(register_charge_amt[58] is null, 0, register_reten_cnt[1]) as register_charge_amt_58_total, if(register_charge_amt[59] is null, 0, register_reten_cnt[1]) as register_charge_amt_59_total, if(register_charge_amt[60] is null, 0, register_reten_cnt[1]) as register_charge_amt_60_total, if(register_charge_amt[61] is null, 0, register_reten_cnt[1]) as register_charge_amt_61_total, if(register_charge_amt[62] is null, 0, register_reten_cnt[1]) as register_charge_amt_62_total, if(register_charge_amt[63] is null, 0, register_reten_cnt[1]) as register_charge_amt_63_total, if(register_charge_amt[64] is null, 0, register_reten_cnt[1]) as register_charge_amt_64_total, if(register_charge_amt[65] is null, 0, register_reten_cnt[1]) as register_charge_amt_65_total, if(register_charge_amt[66] is null, 0, register_reten_cnt[1]) as register_charge_amt_66_total, if(register_charge_amt[67] is null, 0, register_reten_cnt[1]) as register_charge_amt_67_total, if(register_charge_amt[68] is null, 0, register_reten_cnt[1]) as register_charge_amt_68_total, if(register_charge_amt[69] is null, 0, register_reten_cnt[1]) as register_charge_amt_69_total, if(register_charge_amt[70] is null, 0, register_reten_cnt[1]) as register_charge_amt_70_total, if(register_charge_amt[71] is null, 0, register_reten_cnt[1]) as register_charge_amt_71_total, if(register_charge_amt[72] is null, 0, register_reten_cnt[1]) as register_charge_amt_72_total, if(register_charge_amt[73] is null, 0, register_reten_cnt[1]) as register_charge_amt_73_total, if(register_charge_amt[74] is null, 0, register_reten_cnt[1]) as register_charge_amt_74_total, if(register_charge_amt[75] is null, 0, register_reten_cnt[1]) as register_charge_amt_75_total, if(register_charge_amt[76] is null, 0, register_reten_cnt[1]) as register_charge_amt_76_total, if(register_charge_amt[77] is null, 0, register_reten_cnt[1]) as register_charge_amt_77_total, if(register_charge_amt[78] is null, 0, register_reten_cnt[1]) as register_charge_amt_78_total, if(register_charge_amt[79] is null, 0, register_reten_cnt[1]) as register_charge_amt_79_total, if(register_charge_amt[80] is null, 0, register_reten_cnt[1]) as register_charge_amt_80_total, if(register_charge_amt[81] is null, 0, register_reten_cnt[1]) as register_charge_amt_81_total, if(register_charge_amt[82] is null, 0, register_reten_cnt[1]) as register_charge_amt_82_total, if(register_charge_amt[83] is null, 0, register_reten_cnt[1]) as register_charge_amt_83_total, if(register_charge_amt[84] is null, 0, register_reten_cnt[1]) as register_charge_amt_84_total, if(register_charge_amt[85] is null, 0, register_reten_cnt[1]) as register_charge_amt_85_total, if(register_charge_amt[86] is null, 0, register_reten_cnt[1]) as register_charge_amt_86_total, if(register_charge_amt[87] is null, 0, register_reten_cnt[1]) as register_charge_amt_87_total, if(register_charge_amt[88] is null, 0, register_reten_cnt[1]) as register_charge_amt_88_total, if(register_charge_amt[89] is null, 0, register_reten_cnt[1]) as register_charge_amt_89_total, if(register_charge_amt[90] is null, 0, register_reten_cnt[1]) as register_charge_amt_90_total, if(register_charge_amt[91] is null, 0, register_reten_cnt[1]) as register_charge_amt_91_total, if(register_charge_amt[92] is null, 0, register_reten_cnt[1]) as register_charge_amt_92_total, if(register_charge_amt[93] is null, 0, register_reten_cnt[1]) as register_charge_amt_93_total, if(register_charge_amt[94] is null, 0, register_reten_cnt[1]) as register_charge_amt_94_total, if(register_charge_amt[95] is null, 0, register_reten_cnt[1]) as register_charge_amt_95_total, if(register_charge_amt[96] is null, 0, register_reten_cnt[1]) as register_charge_amt_96_total, if(register_charge_amt[97] is null, 0, register_reten_cnt[1]) as register_charge_amt_97_total, if(register_charge_amt[98] is null, 0, register_reten_cnt[1]) as register_charge_amt_98_total, if(register_charge_amt[99] is null, 0, register_reten_cnt[1]) as register_charge_amt_99_total, if(register_charge_amt[100] is null, 0, register_reten_cnt[1]) as register_charge_amt_100_total, if(register_charge_amt[101] is null, 0, register_reten_cnt[1]) as register_charge_amt_101_total, if(register_charge_amt[102] is null, 0, register_reten_cnt[1]) as register_charge_amt_102_total, if(register_charge_amt[103] is null, 0, register_reten_cnt[1]) as register_charge_amt_103_total, if(register_charge_amt[104] is null, 0, register_reten_cnt[1]) as register_charge_amt_104_total, if(register_charge_amt[105] is null, 0, register_reten_cnt[1]) as register_charge_amt_105_total, if(register_charge_amt[106] is null, 0, register_reten_cnt[1]) as register_charge_amt_106_total, if(register_charge_amt[107] is null, 0, register_reten_cnt[1]) as register_charge_amt_107_total, if(register_charge_amt[108] is null, 0, register_reten_cnt[1]) as register_charge_amt_108_total, if(register_charge_amt[109] is null, 0, register_reten_cnt[1]) as register_charge_amt_109_total, if(register_charge_amt[110] is null, 0, register_reten_cnt[1]) as register_charge_amt_110_total, if(register_charge_amt[111] is null, 0, register_reten_cnt[1]) as register_charge_amt_111_total, if(register_charge_amt[112] is null, 0, register_reten_cnt[1]) as register_charge_amt_112_total, if(register_charge_amt[113] is null, 0, register_reten_cnt[1]) as register_charge_amt_113_total, if(register_charge_amt[114] is null, 0, register_reten_cnt[1]) as register_charge_amt_114_total, if(register_charge_amt[115] is null, 0, register_reten_cnt[1]) as register_charge_amt_115_total, if(register_charge_amt[116] is null, 0, register_reten_cnt[1]) as register_charge_amt_116_total, if(register_charge_amt[117] is null, 0, register_reten_cnt[1]) as register_charge_amt_117_total, if(register_charge_amt[118] is null, 0, register_reten_cnt[1]) as register_charge_amt_118_total, if(register_charge_amt[119] is null, 0, register_reten_cnt[1]) as register_charge_amt_119_total, if(register_charge_amt[120] is null, 0, register_reten_cnt[1]) as register_charge_amt_120_total, if(register_charge_amt[121] is null, 0, register_reten_cnt[1]) as register_charge_amt_121_total, if(register_charge_amt[122] is null, 0, register_reten_cnt[1]) as register_charge_amt_122_total, if(register_charge_amt[123] is null, 0, register_reten_cnt[1]) as register_charge_amt_123_total, if(register_charge_amt[124] is null, 0, register_reten_cnt[1]) as register_charge_amt_124_total, if(register_charge_amt[125] is null, 0, register_reten_cnt[1]) as register_charge_amt_125_total, if(register_charge_amt[126] is null, 0, register_reten_cnt[1]) as register_charge_amt_126_total, if(register_charge_amt[127] is null, 0, register_reten_cnt[1]) as register_charge_amt_127_total, if(register_charge_amt[128] is null, 0, register_reten_cnt[1]) as register_charge_amt_128_total, if(register_charge_amt[129] is null, 0, register_reten_cnt[1]) as register_charge_amt_129_total, if(register_charge_amt[130] is null, 0, register_reten_cnt[1]) as register_charge_amt_130_total, if(register_charge_amt[131] is null, 0, register_reten_cnt[1]) as register_charge_amt_131_total, if(register_charge_amt[132] is null, 0, register_reten_cnt[1]) as register_charge_amt_132_total, if(register_charge_amt[133] is null, 0, register_reten_cnt[1]) as register_charge_amt_133_total, if(register_charge_amt[134] is null, 0, register_reten_cnt[1]) as register_charge_amt_134_total, if(register_charge_amt[135] is null, 0, register_reten_cnt[1]) as register_charge_amt_135_total, if(register_charge_amt[136] is null, 0, register_reten_cnt[1]) as register_charge_amt_136_total, if(register_charge_amt[137] is null, 0, register_reten_cnt[1]) as register_charge_amt_137_total, if(register_charge_amt[138] is null, 0, register_reten_cnt[1]) as register_charge_amt_138_total, if(register_charge_amt[139] is null, 0, register_reten_cnt[1]) as register_charge_amt_139_total, if(register_charge_amt[140] is null, 0, register_reten_cnt[1]) as register_charge_amt_140_total, if(register_charge_amt[141] is null, 0, register_reten_cnt[1]) as register_charge_amt_141_total, if(register_charge_amt[142] is null, 0, register_reten_cnt[1]) as register_charge_amt_142_total, if(register_charge_amt[143] is null, 0, register_reten_cnt[1]) as register_charge_amt_143_total, if(register_charge_amt[144] is null, 0, register_reten_cnt[1]) as register_charge_amt_144_total, if(register_charge_amt[145] is null, 0, register_reten_cnt[1]) as register_charge_amt_145_total, if(register_charge_amt[146] is null, 0, register_reten_cnt[1]) as register_charge_amt_146_total, if(register_charge_amt[147] is null, 0, register_reten_cnt[1]) as register_charge_amt_147_total, if(register_charge_amt[148] is null, 0, register_reten_cnt[1]) as register_charge_amt_148_total, if(register_charge_amt[149] is null, 0, register_reten_cnt[1]) as register_charge_amt_149_total, if(register_charge_amt[150] is null, 0, register_reten_cnt[1]) as register_charge_amt_150_total, if(register_charge_amt[151] is null, 0, register_reten_cnt[1]) as register_charge_amt_151_total, if(register_charge_amt[152] is null, 0, register_reten_cnt[1]) as register_charge_amt_152_total, if(register_charge_amt[153] is null, 0, register_reten_cnt[1]) as register_charge_amt_153_total, if(register_charge_amt[154] is null, 0, register_reten_cnt[1]) as register_charge_amt_154_total, if(register_charge_amt[155] is null, 0, register_reten_cnt[1]) as register_charge_amt_155_total, if(register_charge_amt[156] is null, 0, register_reten_cnt[1]) as register_charge_amt_156_total, if(register_charge_amt[157] is null, 0, register_reten_cnt[1]) as register_charge_amt_157_total, if(register_charge_amt[158] is null, 0, register_reten_cnt[1]) as register_charge_amt_158_total, if(register_charge_amt[159] is null, 0, register_reten_cnt[1]) as register_charge_amt_159_total, if(register_charge_amt[160] is null, 0, register_reten_cnt[1]) as register_charge_amt_160_total, if(register_charge_amt[161] is null, 0, register_reten_cnt[1]) as register_charge_amt_161_total, if(register_charge_amt[162] is null, 0, register_reten_cnt[1]) as register_charge_amt_162_total, if(register_charge_amt[163] is null, 0, register_reten_cnt[1]) as register_charge_amt_163_total, if(register_charge_amt[164] is null, 0, register_reten_cnt[1]) as register_charge_amt_164_total, if(register_charge_amt[165] is null, 0, register_reten_cnt[1]) as register_charge_amt_165_total, if(register_charge_amt[166] is null, 0, register_reten_cnt[1]) as register_charge_amt_166_total, if(register_charge_amt[167] is null, 0, register_reten_cnt[1]) as register_charge_amt_167_total, if(register_charge_amt[168] is null, 0, register_reten_cnt[1]) as register_charge_amt_168_total, if(register_charge_amt[169] is null, 0, register_reten_cnt[1]) as register_charge_amt_169_total, if(register_charge_amt[170] is null, 0, register_reten_cnt[1]) as register_charge_amt_170_total, if(register_charge_amt[171] is null, 0, register_reten_cnt[1]) as register_charge_amt_171_total, if(register_charge_amt[172] is null, 0, register_reten_cnt[1]) as register_charge_amt_172_total, if(register_charge_amt[173] is null, 0, register_reten_cnt[1]) as register_charge_amt_173_total, if(register_charge_amt[174] is null, 0, register_reten_cnt[1]) as register_charge_amt_174_total, if(register_charge_amt[175] is null, 0, register_reten_cnt[1]) as register_charge_amt_175_total, if(register_charge_amt[176] is null, 0, register_reten_cnt[1]) as register_charge_amt_176_total, if(register_charge_amt[177] is null, 0, register_reten_cnt[1]) as register_charge_amt_177_total, if(register_charge_amt[178] is null, 0, register_reten_cnt[1]) as register_charge_amt_178_total, if(register_charge_amt[179] is null, 0, register_reten_cnt[1]) as register_charge_amt_179_total, if(register_charge_amt[180] is null, 0, register_reten_cnt[1]) as register_charge_amt_180_total, if(register_charge_amt[186] is null, 0, register_reten_cnt[1]) as register_charge_amt_360_total, register_charge_amt[1] as register_charge_amt_1, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[3] as register_charge_amt_3, register_charge_amt[4] as register_charge_amt_4, register_charge_amt[5] as register_charge_amt_5, register_charge_amt[6] as register_charge_amt_6, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[8] as register_charge_amt_8, register_charge_amt[9] as register_charge_amt_9, register_charge_amt[10] as register_charge_amt_10, register_charge_amt[11] as register_charge_amt_11, register_charge_amt[12] as register_charge_amt_12, register_charge_amt[13] as register_charge_amt_13, register_charge_amt[14] as register_charge_amt_14, register_charge_amt[15] as register_charge_amt_15, register_charge_amt[16] as register_charge_amt_16, register_charge_amt[17] as register_charge_amt_17, register_charge_amt[18] as register_charge_amt_18, register_charge_amt[19] as register_charge_amt_19, register_charge_amt[20] as register_charge_amt_20, register_charge_amt[21] as register_charge_amt_21, register_charge_amt[22] as register_charge_amt_22, register_charge_amt[23] as register_charge_amt_23, register_charge_amt[24] as register_charge_amt_24, register_charge_amt[25] as register_charge_amt_25, register_charge_amt[26] as register_charge_amt_26, register_charge_amt[27] as register_charge_amt_27, register_charge_amt[28] as register_charge_amt_28, register_charge_amt[29] as register_charge_amt_29, register_charge_amt[30] as register_charge_amt_30, register_charge_amt[31] as register_charge_amt_31, register_charge_amt[32] as register_charge_amt_32, register_charge_amt[33] as register_charge_amt_33, register_charge_amt[34] as register_charge_amt_34, register_charge_amt[35] as register_charge_amt_35, register_charge_amt[36] as register_charge_amt_36, register_charge_amt[37] as register_charge_amt_37, register_charge_amt[38] as register_charge_amt_38, register_charge_amt[39] as register_charge_amt_39, register_charge_amt[40] as register_charge_amt_40, register_charge_amt[41] as register_charge_amt_41, register_charge_amt[42] as register_charge_amt_42, register_charge_amt[43] as register_charge_amt_43, register_charge_amt[44] as register_charge_amt_44, register_charge_amt[45] as register_charge_amt_45, register_charge_amt[46] as register_charge_amt_46, register_charge_amt[47] as register_charge_amt_47, register_charge_amt[48] as register_charge_amt_48, register_charge_amt[49] as register_charge_amt_49, register_charge_amt[50] as register_charge_amt_50, register_charge_amt[51] as register_charge_amt_51, register_charge_amt[52] as register_charge_amt_52, register_charge_amt[53] as register_charge_amt_53, register_charge_amt[54] as register_charge_amt_54, register_charge_amt[55] as register_charge_amt_55, register_charge_amt[56] as register_charge_amt_56, register_charge_amt[57] as register_charge_amt_57, register_charge_amt[58] as register_charge_amt_58, register_charge_amt[59] as register_charge_amt_59, register_charge_amt[60] as register_charge_amt_60, register_charge_amt[61] as register_charge_amt_61, register_charge_amt[62] as register_charge_amt_62, register_charge_amt[63] as register_charge_amt_63, register_charge_amt[64] as register_charge_amt_64, register_charge_amt[65] as register_charge_amt_65, register_charge_amt[66] as register_charge_amt_66, register_charge_amt[67] as register_charge_amt_67, register_charge_amt[68] as register_charge_amt_68, register_charge_amt[69] as register_charge_amt_69, register_charge_amt[70] as register_charge_amt_70, register_charge_amt[71] as register_charge_amt_71, register_charge_amt[72] as register_charge_amt_72, register_charge_amt[73] as register_charge_amt_73, register_charge_amt[74] as register_charge_amt_74, register_charge_amt[75] as register_charge_amt_75, register_charge_amt[76] as register_charge_amt_76, register_charge_amt[77] as register_charge_amt_77, register_charge_amt[78] as register_charge_amt_78, register_charge_amt[79] as register_charge_amt_79, register_charge_amt[80] as register_charge_amt_80, register_charge_amt[81] as register_charge_amt_81, register_charge_amt[82] as register_charge_amt_82, register_charge_amt[83] as register_charge_amt_83, register_charge_amt[84] as register_charge_amt_84, register_charge_amt[85] as register_charge_amt_85, register_charge_amt[86] as register_charge_amt_86, register_charge_amt[87] as register_charge_amt_87, register_charge_amt[88] as register_charge_amt_88, register_charge_amt[89] as register_charge_amt_89, register_charge_amt[90] as register_charge_amt_90, register_charge_amt[91] as register_charge_amt_91, register_charge_amt[92] as register_charge_amt_92, register_charge_amt[93] as register_charge_amt_93, register_charge_amt[94] as register_charge_amt_94, register_charge_amt[95] as register_charge_amt_95, register_charge_amt[96] as register_charge_amt_96, register_charge_amt[97] as register_charge_amt_97, register_charge_amt[98] as register_charge_amt_98, register_charge_amt[99] as register_charge_amt_99, register_charge_amt[100] as register_charge_amt_100, register_charge_amt[101] as register_charge_amt_101, register_charge_amt[102] as register_charge_amt_102, register_charge_amt[103] as register_charge_amt_103, register_charge_amt[104] as register_charge_amt_104, register_charge_amt[105] as register_charge_amt_105, register_charge_amt[106] as register_charge_amt_106, register_charge_amt[107] as register_charge_amt_107, register_charge_amt[108] as register_charge_amt_108, register_charge_amt[109] as register_charge_amt_109, register_charge_amt[110] as register_charge_amt_110, register_charge_amt[111] as register_charge_amt_111, register_charge_amt[112] as register_charge_amt_112, register_charge_amt[113] as register_charge_amt_113, register_charge_amt[114] as register_charge_amt_114, register_charge_amt[115] as register_charge_amt_115, register_charge_amt[116] as register_charge_amt_116, register_charge_amt[117] as register_charge_amt_117, register_charge_amt[118] as register_charge_amt_118, register_charge_amt[119] as register_charge_amt_119, register_charge_amt[120] as register_charge_amt_120, register_charge_amt[121] as register_charge_amt_121, register_charge_amt[122] as register_charge_amt_122, register_charge_amt[123] as register_charge_amt_123, register_charge_amt[124] as register_charge_amt_124, register_charge_amt[125] as register_charge_amt_125, register_charge_amt[126] as register_charge_amt_126, register_charge_amt[127] as register_charge_amt_127, register_charge_amt[128] as register_charge_amt_128, register_charge_amt[129] as register_charge_amt_129, register_charge_amt[130] as register_charge_amt_130, register_charge_amt[131] as register_charge_amt_131, register_charge_amt[132] as register_charge_amt_132, register_charge_amt[133] as register_charge_amt_133, register_charge_amt[134] as register_charge_amt_134, register_charge_amt[135] as register_charge_amt_135, register_charge_amt[136] as register_charge_amt_136, register_charge_amt[137] as register_charge_amt_137, register_charge_amt[138] as register_charge_amt_138, register_charge_amt[139] as register_charge_amt_139, register_charge_amt[140] as register_charge_amt_140, register_charge_amt[141] as register_charge_amt_141, register_charge_amt[142] as register_charge_amt_142, register_charge_amt[143] as register_charge_amt_143, register_charge_amt[144] as register_charge_amt_144, register_charge_amt[145] as register_charge_amt_145, register_charge_amt[146] as register_charge_amt_146, register_charge_amt[147] as register_charge_amt_147, register_charge_amt[148] as register_charge_amt_148, register_charge_amt[149] as register_charge_amt_149, register_charge_amt[150] as register_charge_amt_150, register_charge_amt[151] as register_charge_amt_151, register_charge_amt[152] as register_charge_amt_152, register_charge_amt[153] as register_charge_amt_153, register_charge_amt[154] as register_charge_amt_154, register_charge_amt[155] as register_charge_amt_155, register_charge_amt[156] as register_charge_amt_156, register_charge_amt[157] as register_charge_amt_157, register_charge_amt[158] as register_charge_amt_158, register_charge_amt[159] as register_charge_amt_159, register_charge_amt[160] as register_charge_amt_160, register_charge_amt[161] as register_charge_amt_161, register_charge_amt[162] as register_charge_amt_162, register_charge_amt[163] as register_charge_amt_163, register_charge_amt[164] as register_charge_amt_164, register_charge_amt[165] as register_charge_amt_165, register_charge_amt[166] as register_charge_amt_166, register_charge_amt[167] as register_charge_amt_167, register_charge_amt[168] as register_charge_amt_168, register_charge_amt[169] as register_charge_amt_169, register_charge_amt[170] as register_charge_amt_170, register_charge_amt[171] as register_charge_amt_171, register_charge_amt[172] as register_charge_amt_172, register_charge_amt[173] as register_charge_amt_173, register_charge_amt[174] as register_charge_amt_174, register_charge_amt[175] as register_charge_amt_175, register_charge_amt[176] as register_charge_amt_176, register_charge_amt[177] as register_charge_amt_177, register_charge_amt[178] as register_charge_amt_178, register_charge_amt[179] as register_charge_amt_179, register_charge_amt[180] as register_charge_amt_180, register_charge_amt[186] as register_charge_amt_360 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network} and ${os} and ${channel} and ${user_type}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network",
      "os",
      "channel",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "network_group",
      "new_type",
      "install_label"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300270",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, network, register_reten_cnt, if(register_reten_cnt[1] is null, 0, register_reten_cnt[1]) as register_reten_cnt_1_total, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[3] is null, 0, register_reten_cnt[1]) as register_reten_cnt_3_total, if(register_reten_cnt[4] is null, 0, register_reten_cnt[1]) as register_reten_cnt_4_total, if(register_reten_cnt[5] is null, 0, register_reten_cnt[1]) as register_reten_cnt_5_total, if(register_reten_cnt[6] is null, 0, register_reten_cnt[1]) as register_reten_cnt_6_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[8] is null, 0, register_reten_cnt[1]) as register_reten_cnt_8_total, if(register_reten_cnt[9] is null, 0, register_reten_cnt[1]) as register_reten_cnt_9_total, if(register_reten_cnt[10] is null, 0, register_reten_cnt[1]) as register_reten_cnt_10_total, if(register_reten_cnt[11] is null, 0, register_reten_cnt[1]) as register_reten_cnt_11_total, if(register_reten_cnt[12] is null, 0, register_reten_cnt[1]) as register_reten_cnt_12_total, if(register_reten_cnt[13] is null, 0, register_reten_cnt[1]) as register_reten_cnt_13_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[15] is null, 0, register_reten_cnt[1]) as register_reten_cnt_15_total, if(register_reten_cnt[16] is null, 0, register_reten_cnt[1]) as register_reten_cnt_16_total, if(register_reten_cnt[17] is null, 0, register_reten_cnt[1]) as register_reten_cnt_17_total, if(register_reten_cnt[18] is null, 0, register_reten_cnt[1]) as register_reten_cnt_18_total, if(register_reten_cnt[19] is null, 0, register_reten_cnt[1]) as register_reten_cnt_19_total, if(register_reten_cnt[20] is null, 0, register_reten_cnt[1]) as register_reten_cnt_20_total, if(register_reten_cnt[21] is null, 0, register_reten_cnt[1]) as register_reten_cnt_21_total, if(register_reten_cnt[22] is null, 0, register_reten_cnt[1]) as register_reten_cnt_22_total, if(register_reten_cnt[23] is null, 0, register_reten_cnt[1]) as register_reten_cnt_23_total, if(register_reten_cnt[24] is null, 0, register_reten_cnt[1]) as register_reten_cnt_24_total, if(register_reten_cnt[25] is null, 0, register_reten_cnt[1]) as register_reten_cnt_25_total, if(register_reten_cnt[26] is null, 0, register_reten_cnt[1]) as register_reten_cnt_26_total, if(register_reten_cnt[27] is null, 0, register_reten_cnt[1]) as register_reten_cnt_27_total, if(register_reten_cnt[28] is null, 0, register_reten_cnt[1]) as register_reten_cnt_28_total, if(register_reten_cnt[29] is null, 0, register_reten_cnt[1]) as register_reten_cnt_29_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, if(register_reten_cnt[31] is null, 0, register_reten_cnt[1]) as register_reten_cnt_31_total, if(register_reten_cnt[32] is null, 0, register_reten_cnt[1]) as register_reten_cnt_32_total, if(register_reten_cnt[33] is null, 0, register_reten_cnt[1]) as register_reten_cnt_33_total, if(register_reten_cnt[34] is null, 0, register_reten_cnt[1]) as register_reten_cnt_34_total, if(register_reten_cnt[35] is null, 0, register_reten_cnt[1]) as register_reten_cnt_35_total, if(register_reten_cnt[36] is null, 0, register_reten_cnt[1]) as register_reten_cnt_36_total, if(register_reten_cnt[37] is null, 0, register_reten_cnt[1]) as register_reten_cnt_37_total, if(register_reten_cnt[38] is null, 0, register_reten_cnt[1]) as register_reten_cnt_38_total, if(register_reten_cnt[39] is null, 0, register_reten_cnt[1]) as register_reten_cnt_39_total, if(register_reten_cnt[40] is null, 0, register_reten_cnt[1]) as register_reten_cnt_40_total, if(register_reten_cnt[41] is null, 0, register_reten_cnt[1]) as register_reten_cnt_41_total, if(register_reten_cnt[42] is null, 0, register_reten_cnt[1]) as register_reten_cnt_42_total, if(register_reten_cnt[43] is null, 0, register_reten_cnt[1]) as register_reten_cnt_43_total, if(register_reten_cnt[44] is null, 0, register_reten_cnt[1]) as register_reten_cnt_44_total, if(register_reten_cnt[45] is null, 0, register_reten_cnt[1]) as register_reten_cnt_45_total, if(register_reten_cnt[46] is null, 0, register_reten_cnt[1]) as register_reten_cnt_46_total, if(register_reten_cnt[47] is null, 0, register_reten_cnt[1]) as register_reten_cnt_47_total, if(register_reten_cnt[48] is null, 0, register_reten_cnt[1]) as register_reten_cnt_48_total, if(register_reten_cnt[49] is null, 0, register_reten_cnt[1]) as register_reten_cnt_49_total, if(register_reten_cnt[50] is null, 0, register_reten_cnt[1]) as register_reten_cnt_50_total, if(register_reten_cnt[51] is null, 0, register_reten_cnt[1]) as register_reten_cnt_51_total, if(register_reten_cnt[52] is null, 0, register_reten_cnt[1]) as register_reten_cnt_52_total, if(register_reten_cnt[53] is null, 0, register_reten_cnt[1]) as register_reten_cnt_53_total, if(register_reten_cnt[54] is null, 0, register_reten_cnt[1]) as register_reten_cnt_54_total, if(register_reten_cnt[55] is null, 0, register_reten_cnt[1]) as register_reten_cnt_55_total, if(register_reten_cnt[56] is null, 0, register_reten_cnt[1]) as register_reten_cnt_56_total, if(register_reten_cnt[57] is null, 0, register_reten_cnt[1]) as register_reten_cnt_57_total, if(register_reten_cnt[58] is null, 0, register_reten_cnt[1]) as register_reten_cnt_58_total, if(register_reten_cnt[59] is null, 0, register_reten_cnt[1]) as register_reten_cnt_59_total, if(register_reten_cnt[60] is null, 0, register_reten_cnt[1]) as register_reten_cnt_60_total, if(register_reten_cnt[61] is null, 0, register_reten_cnt[1]) as register_reten_cnt_61_total, if(register_reten_cnt[62] is null, 0, register_reten_cnt[1]) as register_reten_cnt_62_total, if(register_reten_cnt[63] is null, 0, register_reten_cnt[1]) as register_reten_cnt_63_total, if(register_reten_cnt[64] is null, 0, register_reten_cnt[1]) as register_reten_cnt_64_total, if(register_reten_cnt[65] is null, 0, register_reten_cnt[1]) as register_reten_cnt_65_total, if(register_reten_cnt[66] is null, 0, register_reten_cnt[1]) as register_reten_cnt_66_total, if(register_reten_cnt[67] is null, 0, register_reten_cnt[1]) as register_reten_cnt_67_total, if(register_reten_cnt[68] is null, 0, register_reten_cnt[1]) as register_reten_cnt_68_total, if(register_reten_cnt[69] is null, 0, register_reten_cnt[1]) as register_reten_cnt_69_total, if(register_reten_cnt[70] is null, 0, register_reten_cnt[1]) as register_reten_cnt_70_total, if(register_reten_cnt[71] is null, 0, register_reten_cnt[1]) as register_reten_cnt_71_total, if(register_reten_cnt[72] is null, 0, register_reten_cnt[1]) as register_reten_cnt_72_total, if(register_reten_cnt[73] is null, 0, register_reten_cnt[1]) as register_reten_cnt_73_total, if(register_reten_cnt[74] is null, 0, register_reten_cnt[1]) as register_reten_cnt_74_total, if(register_reten_cnt[75] is null, 0, register_reten_cnt[1]) as register_reten_cnt_75_total, if(register_reten_cnt[76] is null, 0, register_reten_cnt[1]) as register_reten_cnt_76_total, if(register_reten_cnt[77] is null, 0, register_reten_cnt[1]) as register_reten_cnt_77_total, if(register_reten_cnt[78] is null, 0, register_reten_cnt[1]) as register_reten_cnt_78_total, if(register_reten_cnt[79] is null, 0, register_reten_cnt[1]) as register_reten_cnt_79_total, if(register_reten_cnt[80] is null, 0, register_reten_cnt[1]) as register_reten_cnt_80_total, if(register_reten_cnt[81] is null, 0, register_reten_cnt[1]) as register_reten_cnt_81_total, if(register_reten_cnt[82] is null, 0, register_reten_cnt[1]) as register_reten_cnt_82_total, if(register_reten_cnt[83] is null, 0, register_reten_cnt[1]) as register_reten_cnt_83_total, if(register_reten_cnt[84] is null, 0, register_reten_cnt[1]) as register_reten_cnt_84_total, if(register_reten_cnt[85] is null, 0, register_reten_cnt[1]) as register_reten_cnt_85_total, if(register_reten_cnt[86] is null, 0, register_reten_cnt[1]) as register_reten_cnt_86_total, if(register_reten_cnt[87] is null, 0, register_reten_cnt[1]) as register_reten_cnt_87_total, if(register_reten_cnt[88] is null, 0, register_reten_cnt[1]) as register_reten_cnt_88_total, if(register_reten_cnt[89] is null, 0, register_reten_cnt[1]) as register_reten_cnt_89_total, if(register_reten_cnt[90] is null, 0, register_reten_cnt[1]) as register_reten_cnt_90_total, if(register_reten_cnt[91] is null, 0, register_reten_cnt[1]) as register_reten_cnt_91_total, if(register_reten_cnt[92] is null, 0, register_reten_cnt[1]) as register_reten_cnt_92_total, if(register_reten_cnt[93] is null, 0, register_reten_cnt[1]) as register_reten_cnt_93_total, if(register_reten_cnt[94] is null, 0, register_reten_cnt[1]) as register_reten_cnt_94_total, if(register_reten_cnt[95] is null, 0, register_reten_cnt[1]) as register_reten_cnt_95_total, if(register_reten_cnt[96] is null, 0, register_reten_cnt[1]) as register_reten_cnt_96_total, if(register_reten_cnt[97] is null, 0, register_reten_cnt[1]) as register_reten_cnt_97_total, if(register_reten_cnt[98] is null, 0, register_reten_cnt[1]) as register_reten_cnt_98_total, if(register_reten_cnt[99] is null, 0, register_reten_cnt[1]) as register_reten_cnt_99_total, if(register_reten_cnt[100] is null, 0, register_reten_cnt[1]) as register_reten_cnt_100_total, if(register_reten_cnt[101] is null, 0, register_reten_cnt[1]) as register_reten_cnt_101_total, if(register_reten_cnt[102] is null, 0, register_reten_cnt[1]) as register_reten_cnt_102_total, if(register_reten_cnt[103] is null, 0, register_reten_cnt[1]) as register_reten_cnt_103_total, if(register_reten_cnt[104] is null, 0, register_reten_cnt[1]) as register_reten_cnt_104_total, if(register_reten_cnt[105] is null, 0, register_reten_cnt[1]) as register_reten_cnt_105_total, if(register_reten_cnt[106] is null, 0, register_reten_cnt[1]) as register_reten_cnt_106_total, if(register_reten_cnt[107] is null, 0, register_reten_cnt[1]) as register_reten_cnt_107_total, if(register_reten_cnt[108] is null, 0, register_reten_cnt[1]) as register_reten_cnt_108_total, if(register_reten_cnt[109] is null, 0, register_reten_cnt[1]) as register_reten_cnt_109_total, if(register_reten_cnt[110] is null, 0, register_reten_cnt[1]) as register_reten_cnt_110_total, if(register_reten_cnt[111] is null, 0, register_reten_cnt[1]) as register_reten_cnt_111_total, if(register_reten_cnt[112] is null, 0, register_reten_cnt[1]) as register_reten_cnt_112_total, if(register_reten_cnt[113] is null, 0, register_reten_cnt[1]) as register_reten_cnt_113_total, if(register_reten_cnt[114] is null, 0, register_reten_cnt[1]) as register_reten_cnt_114_total, if(register_reten_cnt[115] is null, 0, register_reten_cnt[1]) as register_reten_cnt_115_total, if(register_reten_cnt[116] is null, 0, register_reten_cnt[1]) as register_reten_cnt_116_total, if(register_reten_cnt[117] is null, 0, register_reten_cnt[1]) as register_reten_cnt_117_total, if(register_reten_cnt[118] is null, 0, register_reten_cnt[1]) as register_reten_cnt_118_total, if(register_reten_cnt[119] is null, 0, register_reten_cnt[1]) as register_reten_cnt_119_total, if(register_reten_cnt[120] is null, 0, register_reten_cnt[1]) as register_reten_cnt_120_total, if(register_reten_cnt[121] is null, 0, register_reten_cnt[1]) as register_reten_cnt_121_total, if(register_reten_cnt[122] is null, 0, register_reten_cnt[1]) as register_reten_cnt_122_total, if(register_reten_cnt[123] is null, 0, register_reten_cnt[1]) as register_reten_cnt_123_total, if(register_reten_cnt[124] is null, 0, register_reten_cnt[1]) as register_reten_cnt_124_total, if(register_reten_cnt[125] is null, 0, register_reten_cnt[1]) as register_reten_cnt_125_total, if(register_reten_cnt[126] is null, 0, register_reten_cnt[1]) as register_reten_cnt_126_total, if(register_reten_cnt[127] is null, 0, register_reten_cnt[1]) as register_reten_cnt_127_total, if(register_reten_cnt[128] is null, 0, register_reten_cnt[1]) as register_reten_cnt_128_total, if(register_reten_cnt[129] is null, 0, register_reten_cnt[1]) as register_reten_cnt_129_total, if(register_reten_cnt[130] is null, 0, register_reten_cnt[1]) as register_reten_cnt_130_total, if(register_reten_cnt[131] is null, 0, register_reten_cnt[1]) as register_reten_cnt_131_total, if(register_reten_cnt[132] is null, 0, register_reten_cnt[1]) as register_reten_cnt_132_total, if(register_reten_cnt[133] is null, 0, register_reten_cnt[1]) as register_reten_cnt_133_total, if(register_reten_cnt[134] is null, 0, register_reten_cnt[1]) as register_reten_cnt_134_total, if(register_reten_cnt[135] is null, 0, register_reten_cnt[1]) as register_reten_cnt_135_total, if(register_reten_cnt[136] is null, 0, register_reten_cnt[1]) as register_reten_cnt_136_total, if(register_reten_cnt[137] is null, 0, register_reten_cnt[1]) as register_reten_cnt_137_total, if(register_reten_cnt[138] is null, 0, register_reten_cnt[1]) as register_reten_cnt_138_total, if(register_reten_cnt[139] is null, 0, register_reten_cnt[1]) as register_reten_cnt_139_total, if(register_reten_cnt[140] is null, 0, register_reten_cnt[1]) as register_reten_cnt_140_total, if(register_reten_cnt[141] is null, 0, register_reten_cnt[1]) as register_reten_cnt_141_total, if(register_reten_cnt[142] is null, 0, register_reten_cnt[1]) as register_reten_cnt_142_total, if(register_reten_cnt[143] is null, 0, register_reten_cnt[1]) as register_reten_cnt_143_total, if(register_reten_cnt[144] is null, 0, register_reten_cnt[1]) as register_reten_cnt_144_total, if(register_reten_cnt[145] is null, 0, register_reten_cnt[1]) as register_reten_cnt_145_total, if(register_reten_cnt[146] is null, 0, register_reten_cnt[1]) as register_reten_cnt_146_total, if(register_reten_cnt[147] is null, 0, register_reten_cnt[1]) as register_reten_cnt_147_total, if(register_reten_cnt[148] is null, 0, register_reten_cnt[1]) as register_reten_cnt_148_total, if(register_reten_cnt[149] is null, 0, register_reten_cnt[1]) as register_reten_cnt_149_total, if(register_reten_cnt[150] is null, 0, register_reten_cnt[1]) as register_reten_cnt_150_total, if(register_reten_cnt[151] is null, 0, register_reten_cnt[1]) as register_reten_cnt_151_total, if(register_reten_cnt[152] is null, 0, register_reten_cnt[1]) as register_reten_cnt_152_total, if(register_reten_cnt[153] is null, 0, register_reten_cnt[1]) as register_reten_cnt_153_total, if(register_reten_cnt[154] is null, 0, register_reten_cnt[1]) as register_reten_cnt_154_total, if(register_reten_cnt[155] is null, 0, register_reten_cnt[1]) as register_reten_cnt_155_total, if(register_reten_cnt[156] is null, 0, register_reten_cnt[1]) as register_reten_cnt_156_total, if(register_reten_cnt[157] is null, 0, register_reten_cnt[1]) as register_reten_cnt_157_total, if(register_reten_cnt[158] is null, 0, register_reten_cnt[1]) as register_reten_cnt_158_total, if(register_reten_cnt[159] is null, 0, register_reten_cnt[1]) as register_reten_cnt_159_total, if(register_reten_cnt[160] is null, 0, register_reten_cnt[1]) as register_reten_cnt_160_total, if(register_reten_cnt[161] is null, 0, register_reten_cnt[1]) as register_reten_cnt_161_total, if(register_reten_cnt[162] is null, 0, register_reten_cnt[1]) as register_reten_cnt_162_total, if(register_reten_cnt[163] is null, 0, register_reten_cnt[1]) as register_reten_cnt_163_total, if(register_reten_cnt[164] is null, 0, register_reten_cnt[1]) as register_reten_cnt_164_total, if(register_reten_cnt[165] is null, 0, register_reten_cnt[1]) as register_reten_cnt_165_total, if(register_reten_cnt[166] is null, 0, register_reten_cnt[1]) as register_reten_cnt_166_total, if(register_reten_cnt[167] is null, 0, register_reten_cnt[1]) as register_reten_cnt_167_total, if(register_reten_cnt[168] is null, 0, register_reten_cnt[1]) as register_reten_cnt_168_total, if(register_reten_cnt[169] is null, 0, register_reten_cnt[1]) as register_reten_cnt_169_total, if(register_reten_cnt[170] is null, 0, register_reten_cnt[1]) as register_reten_cnt_170_total, if(register_reten_cnt[171] is null, 0, register_reten_cnt[1]) as register_reten_cnt_171_total, if(register_reten_cnt[172] is null, 0, register_reten_cnt[1]) as register_reten_cnt_172_total, if(register_reten_cnt[173] is null, 0, register_reten_cnt[1]) as register_reten_cnt_173_total, if(register_reten_cnt[174] is null, 0, register_reten_cnt[1]) as register_reten_cnt_174_total, if(register_reten_cnt[175] is null, 0, register_reten_cnt[1]) as register_reten_cnt_175_total, if(register_reten_cnt[176] is null, 0, register_reten_cnt[1]) as register_reten_cnt_176_total, if(register_reten_cnt[177] is null, 0, register_reten_cnt[1]) as register_reten_cnt_177_total, if(register_reten_cnt[178] is null, 0, register_reten_cnt[1]) as register_reten_cnt_178_total, if(register_reten_cnt[179] is null, 0, register_reten_cnt[1]) as register_reten_cnt_179_total, if(register_reten_cnt[180] is null, 0, register_reten_cnt[1]) as register_reten_cnt_180_total, if(register_reten_cnt[186] is null, 0, register_reten_cnt[1]) as register_reten_cnt_360_total, register_reten_cnt[1] as register_reten_cnt_1, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[3] as register_reten_cnt_3, register_reten_cnt[4] as register_reten_cnt_4, register_reten_cnt[5] as register_reten_cnt_5, register_reten_cnt[6] as register_reten_cnt_6, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[8] as register_reten_cnt_8, register_reten_cnt[9] as register_reten_cnt_9, register_reten_cnt[10] as register_reten_cnt_10, register_reten_cnt[11] as register_reten_cnt_11, register_reten_cnt[12] as register_reten_cnt_12, register_reten_cnt[13] as register_reten_cnt_13, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[15] as register_reten_cnt_15, register_reten_cnt[16] as register_reten_cnt_16, register_reten_cnt[17] as register_reten_cnt_17, register_reten_cnt[18] as register_reten_cnt_18, register_reten_cnt[19] as register_reten_cnt_19, register_reten_cnt[20] as register_reten_cnt_20, register_reten_cnt[21] as register_reten_cnt_21, register_reten_cnt[22] as register_reten_cnt_22, register_reten_cnt[23] as register_reten_cnt_23, register_reten_cnt[24] as register_reten_cnt_24, register_reten_cnt[25] as register_reten_cnt_25, register_reten_cnt[26] as register_reten_cnt_26, register_reten_cnt[27] as register_reten_cnt_27, register_reten_cnt[28] as register_reten_cnt_28, register_reten_cnt[29] as register_reten_cnt_29, register_reten_cnt[30] as register_reten_cnt_30, register_reten_cnt[31] as register_reten_cnt_31, register_reten_cnt[32] as register_reten_cnt_32, register_reten_cnt[33] as register_reten_cnt_33, register_reten_cnt[34] as register_reten_cnt_34, register_reten_cnt[35] as register_reten_cnt_35, register_reten_cnt[36] as register_reten_cnt_36, register_reten_cnt[37] as register_reten_cnt_37, register_reten_cnt[38] as register_reten_cnt_38, register_reten_cnt[39] as register_reten_cnt_39, register_reten_cnt[40] as register_reten_cnt_40, register_reten_cnt[41] as register_reten_cnt_41, register_reten_cnt[42] as register_reten_cnt_42, register_reten_cnt[43] as register_reten_cnt_43, register_reten_cnt[44] as register_reten_cnt_44, register_reten_cnt[45] as register_reten_cnt_45, register_reten_cnt[46] as register_reten_cnt_46, register_reten_cnt[47] as register_reten_cnt_47, register_reten_cnt[48] as register_reten_cnt_48, register_reten_cnt[49] as register_reten_cnt_49, register_reten_cnt[50] as register_reten_cnt_50, register_reten_cnt[51] as register_reten_cnt_51, register_reten_cnt[52] as register_reten_cnt_52, register_reten_cnt[53] as register_reten_cnt_53, register_reten_cnt[54] as register_reten_cnt_54, register_reten_cnt[55] as register_reten_cnt_55, register_reten_cnt[56] as register_reten_cnt_56, register_reten_cnt[57] as register_reten_cnt_57, register_reten_cnt[58] as register_reten_cnt_58, register_reten_cnt[59] as register_reten_cnt_59, register_reten_cnt[60] as register_reten_cnt_60, register_reten_cnt[61] as register_reten_cnt_61, register_reten_cnt[62] as register_reten_cnt_62, register_reten_cnt[63] as register_reten_cnt_63, register_reten_cnt[64] as register_reten_cnt_64, register_reten_cnt[65] as register_reten_cnt_65, register_reten_cnt[66] as register_reten_cnt_66, register_reten_cnt[67] as register_reten_cnt_67, register_reten_cnt[68] as register_reten_cnt_68, register_reten_cnt[69] as register_reten_cnt_69, register_reten_cnt[70] as register_reten_cnt_70, register_reten_cnt[71] as register_reten_cnt_71, register_reten_cnt[72] as register_reten_cnt_72, register_reten_cnt[73] as register_reten_cnt_73, register_reten_cnt[74] as register_reten_cnt_74, register_reten_cnt[75] as register_reten_cnt_75, register_reten_cnt[76] as register_reten_cnt_76, register_reten_cnt[77] as register_reten_cnt_77, register_reten_cnt[78] as register_reten_cnt_78, register_reten_cnt[79] as register_reten_cnt_79, register_reten_cnt[80] as register_reten_cnt_80, register_reten_cnt[81] as register_reten_cnt_81, register_reten_cnt[82] as register_reten_cnt_82, register_reten_cnt[83] as register_reten_cnt_83, register_reten_cnt[84] as register_reten_cnt_84, register_reten_cnt[85] as register_reten_cnt_85, register_reten_cnt[86] as register_reten_cnt_86, register_reten_cnt[87] as register_reten_cnt_87, register_reten_cnt[88] as register_reten_cnt_88, register_reten_cnt[89] as register_reten_cnt_89, register_reten_cnt[90] as register_reten_cnt_90, register_reten_cnt[91] as register_reten_cnt_91, register_reten_cnt[92] as register_reten_cnt_92, register_reten_cnt[93] as register_reten_cnt_93, register_reten_cnt[94] as register_reten_cnt_94, register_reten_cnt[95] as register_reten_cnt_95, register_reten_cnt[96] as register_reten_cnt_96, register_reten_cnt[97] as register_reten_cnt_97, register_reten_cnt[98] as register_reten_cnt_98, register_reten_cnt[99] as register_reten_cnt_99, register_reten_cnt[100] as register_reten_cnt_100, register_reten_cnt[101] as register_reten_cnt_101, register_reten_cnt[102] as register_reten_cnt_102, register_reten_cnt[103] as register_reten_cnt_103, register_reten_cnt[104] as register_reten_cnt_104, register_reten_cnt[105] as register_reten_cnt_105, register_reten_cnt[106] as register_reten_cnt_106, register_reten_cnt[107] as register_reten_cnt_107, register_reten_cnt[108] as register_reten_cnt_108, register_reten_cnt[109] as register_reten_cnt_109, register_reten_cnt[110] as register_reten_cnt_110, register_reten_cnt[111] as register_reten_cnt_111, register_reten_cnt[112] as register_reten_cnt_112, register_reten_cnt[113] as register_reten_cnt_113, register_reten_cnt[114] as register_reten_cnt_114, register_reten_cnt[115] as register_reten_cnt_115, register_reten_cnt[116] as register_reten_cnt_116, register_reten_cnt[117] as register_reten_cnt_117, register_reten_cnt[118] as register_reten_cnt_118, register_reten_cnt[119] as register_reten_cnt_119, register_reten_cnt[120] as register_reten_cnt_120, register_reten_cnt[121] as register_reten_cnt_121, register_reten_cnt[122] as register_reten_cnt_122, register_reten_cnt[123] as register_reten_cnt_123, register_reten_cnt[124] as register_reten_cnt_124, register_reten_cnt[125] as register_reten_cnt_125, register_reten_cnt[126] as register_reten_cnt_126, register_reten_cnt[127] as register_reten_cnt_127, register_reten_cnt[128] as register_reten_cnt_128, register_reten_cnt[129] as register_reten_cnt_129, register_reten_cnt[130] as register_reten_cnt_130, register_reten_cnt[131] as register_reten_cnt_131, register_reten_cnt[132] as register_reten_cnt_132, register_reten_cnt[133] as register_reten_cnt_133, register_reten_cnt[134] as register_reten_cnt_134, register_reten_cnt[135] as register_reten_cnt_135, register_reten_cnt[136] as register_reten_cnt_136, register_reten_cnt[137] as register_reten_cnt_137, register_reten_cnt[138] as register_reten_cnt_138, register_reten_cnt[139] as register_reten_cnt_139, register_reten_cnt[140] as register_reten_cnt_140, register_reten_cnt[141] as register_reten_cnt_141, register_reten_cnt[142] as register_reten_cnt_142, register_reten_cnt[143] as register_reten_cnt_143, register_reten_cnt[144] as register_reten_cnt_144, register_reten_cnt[145] as register_reten_cnt_145, register_reten_cnt[146] as register_reten_cnt_146, register_reten_cnt[147] as register_reten_cnt_147, register_reten_cnt[148] as register_reten_cnt_148, register_reten_cnt[149] as register_reten_cnt_149, register_reten_cnt[150] as register_reten_cnt_150, register_reten_cnt[151] as register_reten_cnt_151, register_reten_cnt[152] as register_reten_cnt_152, register_reten_cnt[153] as register_reten_cnt_153, register_reten_cnt[154] as register_reten_cnt_154, register_reten_cnt[155] as register_reten_cnt_155, register_reten_cnt[156] as register_reten_cnt_156, register_reten_cnt[157] as register_reten_cnt_157, register_reten_cnt[158] as register_reten_cnt_158, register_reten_cnt[159] as register_reten_cnt_159, register_reten_cnt[160] as register_reten_cnt_160, register_reten_cnt[161] as register_reten_cnt_161, register_reten_cnt[162] as register_reten_cnt_162, register_reten_cnt[163] as register_reten_cnt_163, register_reten_cnt[164] as register_reten_cnt_164, register_reten_cnt[165] as register_reten_cnt_165, register_reten_cnt[166] as register_reten_cnt_166, register_reten_cnt[167] as register_reten_cnt_167, register_reten_cnt[168] as register_reten_cnt_168, register_reten_cnt[169] as register_reten_cnt_169, register_reten_cnt[170] as register_reten_cnt_170, register_reten_cnt[171] as register_reten_cnt_171, register_reten_cnt[172] as register_reten_cnt_172, register_reten_cnt[173] as register_reten_cnt_173, register_reten_cnt[174] as register_reten_cnt_174, register_reten_cnt[175] as register_reten_cnt_175, register_reten_cnt[176] as register_reten_cnt_176, register_reten_cnt[177] as register_reten_cnt_177, register_reten_cnt[178] as register_reten_cnt_178, register_reten_cnt[179] as register_reten_cnt_179, register_reten_cnt[180] as register_reten_cnt_180, register_reten_cnt[186] as register_reten_cnt_360 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${user_type} and ${os} and ${channel} and ${network}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "user_type",
      "os",
      "channel",
      "network"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300271",
    "ds_schema": "ba",
    "set_name": "离线卡牌PRO按DAU排序渠道TOP3",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( select logymd, channel, sum(active_cnt) as active_cnt from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, channel), ranked_channels AS( SELECT channel, avg(active_cnt) AS active_cnt, ROW_NUMBER() OVER( ORDER BY avg(active_cnt) DESC) AS channel_rank FROM base_data GROUP BY channel) SELECT channel, active_cnt FROM ranked_channels where channel_rank <= 3",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300272",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——活跃",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, network , max(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_login a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) GROUP BY logymd, region, country, network",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300273",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——新增用户数",
    "set_type": "sql",
    "set_sql": " select country, region, max(day_cnt) as register_cnt from mt_ads_realtime.realtime_create_role a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300274",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——收入金额",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_amt) as pay_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300275",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——arpu",
    "set_type": "sql",
    "set_sql": "with t_charge_view as( select sum(pay_amt) as pay_amt, 'join_key' AS join_key from ( select country, region, max(day_amt) as pay_amt from mt_ads_realtime.realtime_charge a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region ) as payAmtView), t_dau_view as ( select sum(active_cnt) as active_cnt, 'join_key' AS join_key from ( SELECT logymd, region, country, network , max(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_login a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) GROUP BY logymd, region, country, network) as dauView ) select pay_amt, active_cnt from t_charge_view a left join t_dau_view b on a.join_key = b.join_key",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300276",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——充值玩家数",
    "set_type": "sql",
    "set_sql": " select country, region, max(day_cnt) as register_cnt from mt_ads_realtime.realtime_create_role a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300277",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——付费玩家数",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_charge_cnt",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_cnt"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300278",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——付费率",
    "set_type": "sql",
    "set_sql": "with t_charge_cnt_view as( select sum(pay_cnt) as pay_cnt, 'join_key' AS join_key from ( select country, region, max(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region) as payAmtView), t_dau_view as ( select sum(active_cnt) as active_cnt, 'join_key' AS join_key from ( SELECT logymd, region, country, network , max(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_login a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) GROUP BY logymd, region, country, network ) as dauView ) select pay_cnt, active_cnt from t_charge_cnt_view a left join t_dau_view b on a.join_key = b.join_key",
    "wide_table": "mt_ads_realtime.realtime_charge_cnt",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300279",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时指标卡——arppu",
    "set_type": "sql",
    "set_sql": "with t_charge_cnt_view as( select sum(pay_cnt) as pay_cnt, 'join_key' AS join_key from ( select country, region, max(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region) as payAmtView), t_pay_amt_view as ( select sum(pay_amt) as pay_amt, 'join_key' AS join_key from ( select country, region, max(day_amt) as pay_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region) as payAmtView ) select pay_cnt, pay_amt from t_charge_cnt_view a left join t_pay_amt_view b on a.join_key = b.join_key",
    "wide_table": "mt_ads_realtime.realtime_charge_cnt",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300280",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——dau",
    "set_type": "sql",
    "set_sql": "SELECT five_min.logymd as logymd, five_min.point as point, five_min.day_cnt as active_cnt, hour.point_cnt as point_active_cnt FROM( SELECT logymd, point, sum(point_cnt) AS point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_login a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type}) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN ( SELECT logymd, point, sum(point_cnt) as point_cnt FROM mt_ads_realtime.realtime_login_hour a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} GROUP BY logymd, point) as hour on five_min.logymd = hour.logymd and five_min.point = hour.point",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300281",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——收入金额",
    "set_type": "sql",
    "set_sql": " SELECT logymd, point, sum(point_amt) AS point_pay_amt, sum(CASE WHEN original_point = max_point_in_hour THEN day_amt ELSE 0 END) AS pay_amt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_amt, day_amt FROM mt_ads_realtime.realtime_charge a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type}) AS tempView GROUP BY logymd, point ",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300282",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——新增用户数",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_cnt) AS point_register_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS register_cnt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_create_role a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_nova WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type}) AS tempView GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_nova"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country_nova"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300283",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——付费用户数",
    "set_type": "sql",
    "set_sql": " SELECT five_min.logymd as logymd, five_min.point as point, five_min.day_cnt as pay_cnt, hour.point_cnt as point_pay_cnt FROM( SELECT logymd, point, sum(point_cnt) AS point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_charge_cnt a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type}) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN ( SELECT logymd, point, sum(point_cnt) as point_cnt FROM mt_ads_realtime.realtime_charge_cnt_hour a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} GROUP BY logymd, point) as hour on five_min.logymd = hour.logymd and five_min.point = hour.point ",
    "wide_table": "mt_ads_realtime.realtime_charge_cnt",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge_cnt_hour"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge_cnt_hour",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300284",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——arpu",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select logymd, point, sum(point_cnt) as dau_point_cnt, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point), t_dau_hour_view as( select logymd, point, sum(point_cnt) as dau_point_cnt from mt_ads_realtime.realtime_login_hour a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point ), t_charge_view as( select logymd, point, sum(point_amt) as charge_point_amt, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point ), t_view as( select COALESCE(dau.logymd, charge.logymd) as logymd, COALESCE(dau.point, charge.point) as point, charge_point_amt, dau_point_cnt, charge_day_amt, dau_day_cnt from t_charge_view charge full join t_dau_view dau on charge.logymd = dau.logymd and charge.point = dau.point ) SELECT five_min.logymd as logymd, five_min.point as point, five_min.charge_point_amt as point_pay_amt, hour.dau_point_cnt as point_active_cnt, five_min.charge_day_amt as pay_amt, five_min.dau_day_cnt as active_cnt from( SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN charge_point_amt ELSE 0 END) AS charge_point_amt, sum(CASE WHEN original_point = max_point_in_hour THEN dau_point_cnt ELSE 0 END) AS dau_point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN charge_day_amt ELSE 0 END) AS charge_day_amt, sum(CASE WHEN original_point = max_point_in_hour THEN dau_day_cnt ELSE 0 END) AS dau_day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, SUM(charge_point_amt) OVER (PARTITION BY logymd, FLOOR(point / 12)) as charge_point_amt, dau_point_cnt, charge_day_amt, dau_day_cnt from t_view) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN t_dau_hour_view as hour on five_min.logymd = hour.logymd and five_min.point = hour.point",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300285",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——付费率",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select logymd, point, sum(point_cnt) as point_active_cnt, sum(day_cnt) as active_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point), t_dau_hour_view as( select logymd, point, sum(point_cnt) as point_active_cnt_hour from mt_ads_realtime.realtime_login_hour a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point ), t_charge_cnt_view as( select logymd, point, sum(point_cnt) as point_pay_cnt, sum(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point ), t_charge_cnt_hour_view as( select logymd, point, sum(point_cnt) as point_pay_cnt_hour, sum(day_cnt) as pay_cnt_hour from mt_ads_realtime.realtime_charge_cnt_hour a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point ), t_view as( select COALESCE(dau.logymd, charge_cnt.logymd) as logymd, COALESCE(dau.point, charge_cnt.point) as point, point_active_cnt, active_cnt, point_pay_cnt, pay_cnt from t_charge_cnt_view charge_cnt full join t_dau_view dau on charge_cnt.logymd = dau.logymd and charge_cnt.point = dau.point ) SELECT five_min.logymd as logymd, five_min.point as point, hour_dau.point_active_cnt_hour as point_active_cnt, hour_charge.point_pay_cnt_hour as point_pay_cnt, five_min.active_cnt as active_cnt, five_min.pay_cnt as pay_cnt from( SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN active_cnt ELSE 0 END) AS active_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN pay_cnt ELSE 0 END) AS pay_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, active_cnt, pay_cnt from t_view) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN t_charge_cnt_hour_view as hour_charge on five_min.logymd = hour_charge.logymd and five_min.point = hour_charge.point LEFT OUTER JOIN t_dau_hour_view as hour_dau on five_min.logymd = hour_dau.logymd and five_min.point = hour_dau.point",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge_cnt_hour"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_login_hour",
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge_cnt_hour",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300286",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——arppu",
    "set_type": "sql",
    "set_sql": "with t_charge_cnt_view as( select logymd, point, sum(point_cnt) as point_pay_cnt, sum(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point), t_charge_cnt_hour_view as( select logymd, point, sum(point_cnt) as point_pay_cnt_hour from mt_ads_realtime.realtime_charge_cnt_hour a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point), t_charge_view as( select logymd, point, sum(point_amt) as point_pay_amt, sum(day_amt) as pay_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point ), t_view as( select COALESCE(charge_cnt.logymd, charge.logymd) as logymd, COALESCE(charge_cnt.point, charge.point) as point, point_pay_cnt, pay_cnt, point_pay_amt, pay_amt from t_charge_view charge full join t_charge_cnt_view charge_cnt on charge.logymd = charge_cnt.logymd and charge.point = charge_cnt.point) SELECT five_min.logymd as logymd, five_min.point as point, five_min.point_pay_amt as point_pay_amt, hour.point_pay_cnt_hour as point_pay_cnt, five_min.pay_amt as pay_amt, five_min.pay_cnt as pay_cnt from( SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN point_pay_amt ELSE 0 END) AS point_pay_amt, sum(CASE WHEN original_point = max_point_in_hour THEN pay_amt ELSE 0 END) AS pay_amt, sum(CASE WHEN original_point = max_point_in_hour THEN pay_cnt ELSE 0 END) AS pay_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, SUM(point_pay_amt) OVER (PARTITION BY logymd, FLOOR(point / 12)) as point_pay_amt, pay_cnt, point_pay_cnt, pay_amt from t_view) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN t_charge_cnt_hour_view as hour on five_min.logymd = hour.logymd and five_min.point = hour.point",
    "wide_table": "mt_ads_realtime.realtime_charge_cnt",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge_cnt_hour",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge_cnt_hour",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300287",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家维度下钻——dau",
    "set_type": "sql",
    "set_sql": " select country, region, max(day_cnt) as active_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300288",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家维度下钻——新增玩家数",
    "set_type": "sql",
    "set_sql": " select country, region, max(day_cnt) as register_cnt from mt_ads_realtime.realtime_create_role a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300289",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家维度下钻——收入金额",
    "set_type": "sql",
    "set_sql": " select country, region, max(day_amt) as pay_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300290",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家维度下钻——付费用户数",
    "set_type": "sql",
    "set_sql": " select country, region, max(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_charge_cnt",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_cnt"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300291",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家维度下钻——付费率",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select region, country, max(day_cnt) as active_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} and point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) group by region, country), t_charge_cnt_view as( select region, country, max(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} and point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) group by region, country) select COALESCE(dau.region, charge_cnt.region) as region, COALESCE(dau.country, charge_cnt.country) as country, active_cnt, pay_cnt from t_charge_cnt_view charge_cnt full join t_dau_view dau on charge_cnt.region = dau.region and charge_cnt.country = dau.country",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge_cnt"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300292",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家维度下钻——arpu",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select country, region, max(day_cnt) as active_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} and point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) group by country, region), t_charge_view as( select country, region, max(day_amt) as pay_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} and point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) group by country, region) select COALESCE(dau.country, charge.country) as country, COALESCE(dau.region, charge.region) as region, pay_amt, active_cnt from t_charge_view charge full join t_dau_view dau on charge.country = dau.country and charge.region = dau.region ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300293",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家维度下钻——arppu",
    "set_type": "sql",
    "set_sql": "with t_charge_cnt_view as( select region, country, max(day_cnt) as pay_cnt from mt_ads_realtime.realtime_charge_cnt a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} and point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) group by region, country), t_charge_view as( select region, country, max(day_amt) as pay_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} and point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) group by region, country) select COALESCE(charge_cnt.region, charge.region) as region, COALESCE(charge_cnt.country, charge.country) as country, pay_cnt, pay_amt from t_charge_view charge full join t_charge_cnt_view charge_cnt on charge.region = charge_cnt.region and charge.country = charge_cnt.country ",
    "wide_table": "mt_ads_realtime.realtime_charge_cnt",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300294",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览在线时长",
    "set_type": "sql",
    "set_sql": "select logymd, point, sum(day_cnt) as active_cnt, sum(day_online_time) as online_dur from mt_ads_realtime.realtime_logout a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by logymd, point",
    "wide_table": "mt_ads_realtime.realtime_logout",
    "fact_tables": [
      "mt_ads_realtime.realtime_logout"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_logout",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300295",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览pcu、acu趋势图",
    "set_type": "sql",
    "set_sql": "WITH t AS( SELECT logymd, point, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_zone_online a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${zoneid} AND ${user_type} GROUP BY logymd, point), t_pcu AS( SELECT logymd, point, SUM(online_num) AS online_num , MAX(SUM(online_num)) OVER(PARTITION BY logymd ORDER BY point) AS pcu , AVG(SUM(online_num)) OVER(PARTITION BY logymd ORDER BY point) AS acu FROM t GROUP BY logymd, point), t_incr AS( SELECT t2.logymd, t1.point FROM ( SELECT point FROM mt_dim.dim_point) t1 CROSS JOIN ( SELECT logymd FROM t GROUP BY logymd) t2), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu , online_num_acu / (point + 1) AS acu FROM ( SELECT *, max(pcu) OVER (PARTITION BY logymd ORDER BY point) AS max_pcu , sum(online_num) OVER (PARTITION BY logymd ORDER BY point) AS online_num_acu FROM ( SELECT COALESCE(t_pcu.logymd, t_incr.logymd) AS logymd , COALESCE(t_pcu.point, t_incr.point) AS point , COALESCE(t_pcu.online_num, 0) AS online_num , COALESCE(t_pcu.pcu, 0) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point) t) t ) SELECT logymd, point, online_num, pcu, acu FROM t_all WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) ORDER BY logymd, point ",
    "wide_table": "mt_ads_realtime.realtime_zone_online",
    "fact_tables": [
      "mt_ads_realtime.realtime_zone_online"
    ],
    "dim_tables": [
      "mt_dim.dim_country",
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_zone_online",
      "mt_dim.dim_country",
      "mt_dim.dim_point"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "zoneid",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300296",
    "ds_schema": "ba",
    "set_name": "实时卡牌PRO留存2-7留",
    "set_type": "sql",
    "set_sql": "SELECT ${DYNAMIC_GROUPBY_DIMS}, sum(register_reten_cnt[1]) AS register_reten_cnt_1, sum(register_reten_cnt[2]) AS register_reten_cnt_2, sum(register_reten_cnt[3]) AS register_reten_cnt_3, sum(register_reten_cnt[4]) AS register_reten_cnt_4, sum(register_reten_cnt[5]) AS register_reten_cnt_5, sum(register_reten_cnt[6]) AS register_reten_cnt_6, sum(register_reten_cnt[7]) AS register_reten_cnt_7, sum(IF(register_reten_cnt[2] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_2_total, sum(IF(register_reten_cnt[3] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_3_total, sum(IF(register_reten_cnt[4] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_4_total, sum(IF(register_reten_cnt[5] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_5_total, sum(IF(register_reten_cnt[6] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_6_total, sum(IF(register_reten_cnt[7] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_7_total FROM mt_ads_realtime.realtime_reten_ltv_df a LEFT OUTER JOIN( SELECT region, country_type , definition_type , country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} GROUP BY ${DYNAMIC_GROUPBY_DIMS}",
    "wide_table": "mt_ads_realtime.realtime_reten_ltv_df",
    "fact_tables": [
      "mt_ads_realtime.realtime_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "DYNAMIC_GROUPBY_DIMS",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300297",
    "ds_schema": "ba",
    "set_name": "welfy实时指标汇总dau\\新增用户数等",
    "set_type": "sql",
    "set_sql": " SELECT country, region, max(active_cnt) AS active_cnt , max(create_role_cnt) AS register_cnt, max(pay_cnt) AS pay_cnt , max(pay_amt) AS pay_amt FROM( SELECT granularity_type, date_type, appname, logymd, point , country, network, day_cnt AS active_cnt, 0 AS create_role_cnt, 0 AS pay_cnt , 0 AS pay_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_login UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, network, 0 AS active_cnt, day_cnt AS create_role_cnt, 0 AS pay_cnt , 0 AS pay_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_create_role UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, network, 0 AS active_cnt, 0 AS create_role_cnt, day_cnt AS pay_cnt , 0 AS pay_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_charge_cnt UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, network, 0 AS active_cnt, 0 AS create_role_cnt, 0 AS pay_cnt , day_amt AS pay_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_charge) a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${user_type} GROUP BY country, region",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300298",
    "ds_schema": "ba",
    "set_name": "welfy实时指标汇总人均在线时长",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, max(day_cnt) AS active_cnt, max(day_online_time) AS online_dur FROM mt_ads_realtime.realtime_logout a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} GROUP BY logymd, region, country",
    "wide_table": "mt_ads_realtime.realtime_logout",
    "fact_tables": [
      "mt_ads_realtime.realtime_logout"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_logout",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300299",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览指标卡(剔除刷号)-DAU、新增玩家数、收入金额、充值玩家数",
    "set_type": "sql",
    "set_sql": "SELECT logymd, country, max(IF(event = 'login', day_cnt, NULL)) AS active_cnt, max(IF(event = 'charge', day_cnt, NULL)) AS pay_amt, max(IF(event = 'charge_cnt', day_cnt, NULL)) AS pay_cnt, max(IF(event = 'create', day_cnt, NULL)) AS register_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point <=( SELECT IF(${IS_USE_CURRENT_POINT}, floor((HOUR(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) GROUP BY logymd, country",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300300",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览趋势图(剔除刷号)-DAU",
    "set_type": "sql",
    "set_sql": "SELECT five_min.logymd AS logymd, five_min.point AS point, five_min.active_cnt AS active_cnt, hour.point_active_cnt AS point_active_cnt FROM( SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN active_cnt ELSE 0 END) AS active_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point AS original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) AS max_point_in_hour, day_cnt AS active_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND event = 'login' AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point >= 0) AS tempView GROUP BY logymd, point) AS five_min LEFT OUTER JOIN ( SELECT logymd, point, sum(point_cnt) AS point_active_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND event = 'login_hour' AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point >= 0 GROUP BY logymd, point) AS hour ON five_min.logymd = hour.logymd AND five_min.point = hour.point ",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300301",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览趋势图(剔除刷号)-新增玩家数、收入金额、充值玩家数",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_active_cnt) AS point_active_cnt, sum(point_pay_amt) AS point_pay_amt, sum(point_pay_cnt) AS point_pay_cnt, sum(point_register_cnt) AS point_register_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN active_cnt ELSE null END) AS active_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN pay_amt ELSE null END) AS pay_amt, sum(CASE WHEN original_point = max_point_in_hour THEN pay_cnt ELSE null END) AS pay_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN register_cnt ELSE null END) AS register_cnt FROM( SELECT logymd, FLOOR(point / 12) AS point, point AS original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) AS max_point_in_hour, country, IF(event = 'login', day_cnt, NULL) AS active_cnt, IF(event = 'charge', day_cnt, NULL) AS pay_amt, IF(event = 'charge_cnt', day_cnt, NULL) AS pay_cnt, IF(event = 'create', day_cnt, NULL) AS register_cnt, IF(event = 'login', point_cnt, NULL) AS point_active_cnt, IF(event = 'charge', point_cnt, NULL) AS point_pay_amt, IF(event = 'charge_cnt', point_cnt, NULL) AS point_pay_cnt, IF(event = 'create', point_cnt, NULL) AS point_register_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point >= 0) AS tempView GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300302",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时概览区域国家(剔除刷号)-DAU、新增玩家数、收入金额、充值玩家数",
    "set_type": "sql",
    "set_sql": " SELECT region, country, max(IF(event = 'login', day_cnt, NULL)) AS active_cnt, max(IF(event = 'charge', day_cnt, NULL)) AS pay_amt, max(IF(event = 'charge_cnt', day_cnt, NULL)) AS pay_cnt, max(IF(event = 'create', day_cnt, NULL)) AS register_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point <=( SELECT IF(${IS_USE_CURRENT_POINT}, floor((HOUR(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) GROUP BY region, country",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300303",
    "ds_schema": "ba",
    "set_name": "实时概览卡牌PRO人均在线时长(剔除刷号)",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(active_cnt) AS active_cnt, sum(online_dur) AS online_dur FROM( SELECT logymd, appname, point, granularity_type, date_type, country, user_type, event, day_arr[1] AS active_cnt, day_arr[2] AS online_dur FROM mt_ads_realtime.ads_realtime_batch_data_di) a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point >= 0 AND event = 'logout_hour' GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300304",
    "ds_schema": "ba",
    "set_name": "实时卡牌PRO指标汇总DAU\\ARRPU\\ARPU(剔除刷号)",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, max(IF(event = 'login', day_cnt, NULL)) AS active_cnt, max(IF(event = 'charge', day_cnt, NULL)) AS pay_amt, max(IF(event = 'charge_cnt', day_cnt, NULL)) AS pay_cnt, max(IF(event = 'create', day_cnt, NULL)) AS register_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} GROUP BY logymd, region, country",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300305",
    "ds_schema": "ba",
    "set_name": "实时概览指标汇总卡牌PRO人均在线时长(剔除刷号)",
    "set_type": "sql",
    "set_sql": " SELECT logymd, region, country, max(active_cnt) AS active_cnt, max(online_dur) AS online_dur FROM( SELECT logymd, appname, granularity_type, date_type, user_type, country, event, day_arr[1] AS active_cnt, day_arr[2] AS online_dur FROM mt_ads_realtime.ads_realtime_batch_data_di) a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND event = 'logout_hour' GROUP BY logymd, region, country",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300306",
    "ds_schema": "ba",
    "set_name": "卡牌PRO实时趋势图——付费用户数(剔除刷号)",
    "set_type": "sql",
    "set_sql": "SELECT five_min.logymd as logymd, five_min.point as point, five_min.pay_cnt as pay_cnt, hour.point_pay_cnt as point_pay_cnt FROM( SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN pay_cnt ELSE 0 END) AS pay_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, day_cnt AS pay_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${appname} and event = 'charge_cnt' AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point >= 0) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN ( SELECT logymd, point, sum(point_cnt) as point_pay_cnt FROM mt_ads_realtime.ads_realtime_batch_data_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${appname} and event = 'charge_cnt_hour' AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} AND point >= 0 GROUP BY logymd, point) as hour on five_min.logymd = hour.logymd and five_min.point = hour.point",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300307",
    "ds_schema": "ba",
    "set_name": "卡牌PRO-分渠道总计联动",
    "set_type": "sql",
    "set_sql": " WITH base_data AS(select logymd, channel, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, channel), grouped_data AS( SELECT logymd, CASE WHEN channel in(#{filter_channel}) THEN channel ELSE '所有其他' END AS channel_group, register_cnt, active_cnt, pay_amt, pay_cnt, online_dur, register_cnt_total FROM base_data) SELECT logymd, channel_group AS channel, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt, sum(online_dur) as online_dur, sum(register_cnt_total) as register_cnt_total FROM grouped_data GROUP BY logymd, channel_group",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300308",
    "ds_schema": "ba",
    "set_name": "实时概览卡牌PRO指标卡-新增次7留",
    "set_type": "sql",
    "set_sql": " SELECT country, region, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d FROM mt_ads_realtime.realtime_point_create_role_retention a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} and point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) group by country, region",
    "wide_table": "mt_ads_realtime.realtime_point_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_point_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_point_create_role_retention",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [
      "network_group",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300309",
    "ds_schema": "ba",
    "set_name": "实时卡牌PRO趋势图新增次、7留",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN login_day_cnt ELSE 0 END) AS login_day_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN create_role_day_cnt ELSE 0 END) AS create_role_day_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN login_day_cnt_7d ELSE 0 END) AS login_day_cnt_7d, sum(CASE WHEN original_point = max_point_in_hour THEN create_role_day_cnt_7d ELSE 0 END) AS create_role_day_cnt_7d from( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d FROM mt_ads_realtime.realtime_point_create_role_retention a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${user_type} and point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512))) AS tempView GROUP BY logymd, point ",
    "wide_table": "mt_ads_realtime.realtime_point_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_point_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_point_create_role_retention",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "user_type",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [
      "network_group",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300310",
    "ds_schema": "ba",
    "set_name": "实时卡牌PRO指标卡趋势图新pcu、acu",
    "set_type": "sql",
    "set_sql": "select null",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "definition_type",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300311",
    "ds_schema": "ba",
    "set_name": "支付中心指标卡趋势图-收入、实收率、份额",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(product_money) as product_money, sum(actual_usd_amt) as actual_usd_amt, sum(if(pay_channel_type = 1, product_money, null)) as third_product_money, sum(if(pay_channel = 'mobapay', product_money, null)) as mp_product_money from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} group by date_range",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300312",
    "ds_schema": "ba",
    "set_name": "支付中心指标卡-下单用户数",
    "set_type": "sql",
    "set_sql": "select count(distinct roleid) as pay_cnt from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type}",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300313",
    "ds_schema": "ba",
    "set_name": "支付中心趋势图-下单用户数",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, count(distinct roleid) as pay_cnt from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} group by date_range",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300314",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-流水金额&下单用户数",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, pay_channel_type, pay_channel, country, bill_country, pay_type, roleid, product_money from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type}",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300315",
    "ds_schema": "ba",
    "set_name": "支付中心汇率、汇损",
    "set_type": "sql",
    "set_sql": "with t_bill_country_top10 as( SELECT bill_country, total_product_money FROM( SELECT bill_country, SUM(product_money) AS total_product_money, ROW_NUMBER() OVER ( ORDER BY SUM(product_money) DESC) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY bill_country) AS ranked_data WHERE rn <= 10) select logymd ,currency ,if(currency = 'USD',1, currency_exchange_rate) as currency_exchange_rate ,if(currency = 'USD',0, exchange_loss) as exchange_loss from ( select date_range as logymd, currency, sum(pay_usd_amt) / sum(cast(pay_amt as decimal(38, 0))) as currency_exchange_rate, sum(pay_usd_amt) / sum(cast(pay_amt as decimal(38, 0))) - sum(product_money)/ sum(cast(pay_amt as decimal(38, 0))) as exchange_loss from mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and bill_country in ( select bill_country from t_bill_country_top10) and ${region} and ${country} and ${sub_pay_channel} and ${pay_type} group by date_range, currency) t ",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300316",
    "ds_schema": "ba",
    "set_name": "支付中心实收率归因分析",
    "set_type": "sql",
    "set_sql": "select T1.pay_amt_country_percent_influence, T1.actual_rate_country_influence, T1.pay_amt_country_percent_influence /(T1.pay_amt_country_percent_influence + T1.actual_rate_country_influence) as pay_amt_country_percent_influence_contribute_rate, T1.actual_rate_country_influence /(T1.pay_amt_country_percent_influence + T1.actual_rate_country_influence) as actual_rate_country_influence_contribute_rate, T2.exchange_rate_influence, T2.exchange_rate_influence /(T1.pay_amt_country_percent_influence + T1.actual_rate_country_influence) as exchange_rate_influence_influence_contribute_rate, T3.channel_product_money_percent_influence, T3.channel_product_money_percent_influence /(T3.channel_product_money_percent_influence + T3.channel_actual_rate_percent_influence) as channel_product_money_percent_influence_contribute_rate, T3.channel_actual_rate_percent_influence, T3.channel_actual_rate_percent_influence /(T3.channel_product_money_percent_influence + T3.channel_actual_rate_percent_influence) as channel_actual_rate_percent_influence_contribute_rate, T3.thrid_channel_product_money_percent_influence, T3.thrid_channel_product_money_percent_influence / T3.channel_product_money_percent_influence as thrid_channel_product_money_percent_influence_contribute_rate, T3.inside_channel_product_money_percent_influence, T3.inside_channel_product_money_percent_influence / T3.channel_product_money_percent_influence as inside_channel_product_money_percent_influence_contribute_rate, T3.thrid_channel_actual_rate_percent_influence, T3.thrid_channel_actual_rate_percent_influence / T3.channel_actual_rate_percent_influence as thrid_channel_actual_rate_percent_influence_contribute_rate, T3.inside_channel_actual_rate_percent_influence, T3.inside_channel_actual_rate_percent_influence / T3.channel_actual_rate_percent_influence as inside_channel_actual_rate_percent_influence_contribute_rate, T4.base_actual_rate, T5.compare_actual_rate,(T4.base_actual_rate - T5.compare_actual_rate) as actual_rate_diff FROM ( select SUM(IF(compare_pay_amt != 0 AND base_pay_amt != 0, (base_country_percent - compare_country_percent) * (compare_actual_rate_country - compare_all_actual_rate), 0)) as `pay_amt_country_percent_influence`, SUM(IF(compare_pay_amt != 0 AND base_pay_amt != 0, (base_actual_rate_country - compare_actual_rate_country) * base_country_percent, 0)) as `actual_rate_country_influence`, 'join_key' as join_key FROM ( SELECT country , compare_pay_amt /**compare流水**/ , compare_country_percent /**compare-国家流水份额**/ , compare_actual_rate_country /**compare-国家实收率**/ , base_pay_amt /**base流水**/ , base_country_percent /**base-国家流水份额**/ , base_actual_rate_country /**base-国家实收率**/ , (base_country_percent - compare_country_percent)/**国家流水份额差异**/ , (base_actual_rate_country - compare_actual_rate_country)/**国家实收率差异**/ , compare_all_pay_amt /**compare全球流水**/ , base_all_pay_amt /**base全球流水**/ , compare_all_actual_rate /**compare全球实收率**/ , base_all_actual_rate /**base全球实收率**/ , (base_pay_amt - compare_pay_amt) / compare_pay_amt /**流水差异百分比**/ , (base_country_percent - compare_country_percent) * (compare_actual_rate_country - compare_all_actual_rate)/**分国家份额影响**/ , (base_actual_rate_country - compare_actual_rate_country) * base_country_percent /**分国家实收率差异影响**/ FROM ( SELECT country , sum(case when date_range = 'compare_date' then product_money_country else 0 end) as `compare_pay_amt` , sum(case when date_range = 'base_date' then product_money_country else 0 end) as `base_pay_amt` , sum(case when date_range = 'compare_date' then all_pay_amt else 0 end) as `compare_all_pay_amt` , sum(case when date_range = 'base_date' then all_pay_amt else 0 end) as `base_all_pay_amt` , sum(case when date_range = 'compare_date' then country_percent else 0 end) as `compare_country_percent` , sum(case when date_range = 'base_date' then country_percent else 0 end) as `base_country_percent` , sum(case when date_range = 'compare_date' then actual_rate_country else 0 end) as `compare_actual_rate_country` , sum(case when date_range = 'base_date' then actual_rate_country else 0 end) as `base_actual_rate_country` , sum(case when date_range = 'compare_date' then all_actual_rate else 0 end) as `compare_all_actual_rate` , sum(case when date_range = 'base_date' then all_actual_rate else 0 end) as `base_all_actual_rate` FROM ( SELECT date_range , country , product_money_country , actual_usd_amt / product_money_country AS actual_rate_country /**分国家实收率**/ , SUM(product_money_country) OVER (PARTITION BY date_range) as all_pay_amt /**全球国家流水**/ , product_money_country / SUM(product_money_country) OVER (PARTITION BY date_range) as country_percent /**国家流水份额**/ , ( SUM(actual_usd_amt) OVER (PARTITION BY date_range) / SUM(product_money_country) OVER (PARTITION BY date_range)) as all_actual_rate /**全球实收率**/ FROM ( SELECT case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end as date_range, country , SUM(product_money) AS product_money_country /**分国家流水**/ , SUM(actual_usd_amt) AS actual_usd_amt /**分国家美金实收金额**/ FROM mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE (logymd between '#{base_start}' and '#{base_end}' or logymd between '#{compare_start}' and '#{compare_end}') and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY country, case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end) t1) t2 GROUP BY country) t3) t4) T1 left join ( SELECT ((new_product_money - compare_product_money) / compare_product_money) * (compare_actual_usd_amt / compare_product_money) as `exchange_rate_influence`, 'join_key' as join_key FROM ( SELECT SUM(new_product_money) AS new_product_money , SUM(compare_product_money) AS compare_product_money , SUM(compare_actual_usd_amt) AS compare_actual_usd_amt FROM ( SELECT currency , cast(compare_product_money * compare_currency_exchange_rate as decimal(30, 10)) / cast(base_currency_exchange_rate as decimal(30, 10)) AS new_product_money , compare_product_money , compare_actual_usd_amt , base_product_money FROM ( SELECT currency , IF(compare_pay_usd_amt = 0, 0, cast(compare_pay_amt as decimal(30, 10)) / cast(compare_pay_usd_amt as decimal(30, 10))) AS compare_currency_exchange_rate , IF(base_pay_usd_amt = 0, 0, cast(base_pay_amt as decimal(30, 10)) / cast(base_pay_usd_amt as decimal(30, 10))) AS base_currency_exchange_rate , compare_product_money , compare_actual_usd_amt , base_product_money FROM ( SELECT currency , SUM(CASE WHEN date_range = 'compare_date' THEN pay_amt ELSE 0 END) AS `compare_pay_amt` , SUM(CASE WHEN date_range = 'compare_date' THEN pay_usd_amt ELSE 0 END) AS `compare_pay_usd_amt` , SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE 0 END) AS `base_product_money` , SUM(CASE WHEN date_range = 'base_date' THEN pay_amt ELSE 0 END) AS `base_pay_amt` , SUM(CASE WHEN date_range = 'base_date' THEN pay_usd_amt ELSE 0 END) AS `base_pay_usd_amt` , SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE 0 END) AS `compare_product_money` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_usd_amt ELSE 0 END) AS `compare_actual_usd_amt` FROM ( SELECT case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end as date_range, currency , SUM(actual_usd_amt) AS actual_usd_amt , SUM(product_money) AS product_money /**分国家流水**/ , SUM(pay_amt) AS pay_amt , SUM(pay_usd_amt) AS pay_usd_amt FROM mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE (logymd between '#{base_start}' and '#{base_end}' or logymd between '#{compare_start}' and '#{compare_end}') and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY currency, case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end) t1 GROUP BY currency) t2) t3 ) t4 ) t5 ) T2 ON T1.join_key = T2.join_key left join ( SELECT SUM(channel_product_money_percent_influence) as channel_product_money_percent_influence, SUM(channel_actual_rate_percent_influence) as channel_actual_rate_percent_influence, SUM(IF(pay_channel_type = 1, channel_product_money_percent_influence, 0)) as thrid_channel_product_money_percent_influence, SUM(IF(pay_channel_type = 2, channel_product_money_percent_influence, 0)) as inside_channel_product_money_percent_influence, SUM(IF(pay_channel_type = 1, channel_actual_rate_percent_influence, 0)) as thrid_channel_actual_rate_percent_influence, SUM(IF(pay_channel_type = 2, channel_actual_rate_percent_influence, 0)) as inside_channel_actual_rate_percent_influence, 'join_key' as join_key FROM ( SELECT country , pay_channel_type , pay_channel , base_product_money_channel_percent - compare_product_money_channel_percent AS `product_money_channel_diff` /**渠道流水份额差异**/ , base_actual_rate_country_channel - compare_actual_rate_country_channel AS `actual_rate_diff` /**渠道实收率差异**/ , (base_product_money_channel_percent - compare_product_money_channel_percent) * (compare_actual_rate_country_channel - compare_actual_rate_country) * compare_product_money_country_percent AS `channel_product_money_percent_influence` /**`渠道份额差异的影响`**/ , (base_actual_rate_country_channel - compare_actual_rate_country_channel) * base_product_money_channel_percent * base_product_money_country_percent AS `channel_actual_rate_percent_influence` /**渠道实收率差异的影响**/ FROM ( SELECT country , pay_channel_type , pay_channel , SUM(CASE WHEN date_range = 'compare_date' THEN product_money_country_percent ELSE NULL END) AS `compare_product_money_country_percent` , SUM(CASE WHEN date_range = 'base_date' THEN product_money_country_percent ELSE NULL END) AS `base_product_money_country_percent` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_rate_country ELSE NULL END) AS `compare_actual_rate_country` , SUM(CASE WHEN date_range = 'base_date' THEN actual_rate_country ELSE NULL END) AS `base_actual_rate_country` , SUM(CASE WHEN date_range = 'compare_date' THEN product_money_channel_percent ELSE NULL END) AS `compare_product_money_channel_percent` /**渠道流水份额**/ , SUM(CASE WHEN date_range = 'base_date' THEN product_money_channel_percent ELSE NULL END) AS `base_product_money_channel_percent`, SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE NULL END) AS `compare_product_money` , SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE NULL END) AS `base_product_money` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_usd_amt ELSE NULL END) / SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE NULL END) AS `compare_actual_rate_country_channel` , SUM(CASE WHEN date_range = 'base_date' THEN actual_usd_amt ELSE NULL END) / SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE NULL END) AS `base_actual_rate_country_channel` FROM ( SELECT date_range , country , pay_channel_type , pay_channel , product_money / SUM(product_money) OVER (PARTITION BY date_range, country) AS product_money_channel_percent /**渠道流水份额**/ , SUM(product_money) OVER (PARTITION BY date_range, country) / SUM(product_money) OVER (PARTITION BY date_range) AS product_money_country_percent /**国家流水份额**/ , SUM(actual_usd_amt) OVER (PARTITION BY date_range, country) / SUM(product_money) OVER (PARTITION BY date_range, country) AS actual_rate_country /**国家实收率**/ , actual_usd_amt , product_money FROM ( SELECT case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end as date_range, country , pay_channel_type , pay_channel , SUM(product_money) AS product_money /**分国家渠道流水**/ , SUM(actual_usd_amt) AS actual_usd_amt /**分国家渠道美金实收金额**/ FROM mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE (logymd between '#{base_start}' and '#{base_end}' or logymd between '#{compare_start}' and '#{compare_end}') and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY country, case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end, pay_channel_type, pay_channel) t1) t2 GROUP BY country, pay_channel_type, pay_channel) t3) t4 ) T3 ON T1.join_key = T3.join_key left join ( select sum(actual_usd_amt) / sum(product_money) as base_actual_rate, 'join_key' as join_key from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where logymd between '#{base_start}' and '#{base_end}' and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} ) T4 on T1.join_key = T4.join_key left join ( select sum(actual_usd_amt) / sum(product_money) as compare_actual_rate, 'join_key' as join_key from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where logymd between '#{compare_start}' and '#{compare_end}' and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} ) T5 on T1.join_key = T5.join_key",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "logymd"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300317",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率",
    "set_type": "sql",
    "set_sql": "select country, currency, product_money, pay_channel, if(pay_channel_type = 1, product_money, null) as thrid_product_money, if(pay_channel_type = 2, product_money, null) as inside_product_money, actual_usd_amt, if(pay_channel_type = 1, actual_usd_amt, null) as thrid_actual_usd_amt, if(pay_channel_type = 2, actual_usd_amt, null) as inside_actual_usd_amt, pay_amt, pay_usd_amt from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type}",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300318",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率-分国家归因分析",
    "set_type": "sql",
    "set_sql": " SELECT country , IF(compare_pay_amt != 0 AND base_pay_amt != 0,(base_country_percent - compare_country_percent) * (compare_actual_rate_country - compare_all_actual_rate), 0) * 100 as pay_amt_country_percent_influence, IF(compare_pay_amt != 0 AND base_pay_amt != 0, (base_actual_rate_country - compare_actual_rate_country) * base_country_percent, 0) * 100 as actual_rate_country_influence FROM ( SELECT country , sum(case when date_range = 'compare_date' then product_money_country else 0 end) as `compare_pay_amt` , sum(case when date_range = 'base_date' then product_money_country else 0 end) as `base_pay_amt` , sum(case when date_range = 'compare_date' then all_pay_amt else 0 end) as `compare_all_pay_amt` , sum(case when date_range = 'base_date' then all_pay_amt else 0 end) as `base_all_pay_amt` , sum(case when date_range = 'compare_date' then country_percent else 0 end) as `compare_country_percent` , sum(case when date_range = 'base_date' then country_percent else 0 end) as `base_country_percent` , sum(case when date_range = 'compare_date' then actual_rate_country else 0 end) as `compare_actual_rate_country` , sum(case when date_range = 'base_date' then actual_rate_country else 0 end) as `base_actual_rate_country` , sum(case when date_range = 'compare_date' then all_actual_rate else 0 end) as `compare_all_actual_rate` , sum(case when date_range = 'base_date' then all_actual_rate else 0 end) as `base_all_actual_rate` FROM ( SELECT date_range , country , product_money_country , actual_usd_amt / product_money_country AS actual_rate_country /**分国家实收率**/ , SUM(product_money_country) OVER (PARTITION BY date_range) as all_pay_amt /**全球国家流水**/ , product_money_country / SUM(product_money_country) OVER (PARTITION BY date_range) as country_percent /**国家流水份额**/ , ( SUM(actual_usd_amt) OVER (PARTITION BY date_range) / SUM(product_money_country) OVER (PARTITION BY date_range)) as all_actual_rate /**全球实收率**/ FROM ( SELECT case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end as date_range, country , SUM(product_money) AS product_money_country /**分国家流水**/ , SUM(actual_usd_amt) AS actual_usd_amt /**分国家美金实收金额**/ FROM mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE (logymd between '#{base_start}' and '#{base_end}' or logymd between '#{compare_start}' and '#{compare_end}') and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY country, case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end) t1) t2 GROUP BY country) t3",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "logymd"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300319",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率-三方&端内",
    "set_type": "sql",
    "set_sql": " SELECT country, sum(channel_product_money_percent_influence * 100) as channel_product_money_percent_influence, sum(channel_actual_rate_percent_influence * 100) as channel_actual_rate_percent_influence, sum(IF(pay_channel_type = 1, channel_product_money_percent_influence * 100, 0)) as thrid_channel_product_money_percent_influence, sum(IF(pay_channel_type = 2, channel_product_money_percent_influence * 100, 0)) as inside_channel_product_money_percent_influence, sum(IF(pay_channel_type = 1, channel_actual_rate_percent_influence * 100, 0)) as thrid_channel_actual_rate_percent_influence, sum(IF(pay_channel_type = 2, channel_actual_rate_percent_influence * 100, 0)) as inside_channel_actual_rate_percent_influence FROM( SELECT country , pay_channel_type , pay_channel , base_product_money_channel_percent - compare_product_money_channel_percent AS `product_money_channel_diff` /**渠道流水份额差异**/ , base_actual_rate_country_channel - compare_actual_rate_country_channel AS `actual_rate_diff` /**渠道实收率差异**/ , (base_product_money_channel_percent - compare_product_money_channel_percent) * (compare_actual_rate_country_channel - compare_actual_rate_country) * compare_product_money_country_percent AS `channel_product_money_percent_influence` /**`渠道份额差异的影响`**/ , (base_actual_rate_country_channel - compare_actual_rate_country_channel) * base_product_money_channel_percent * base_product_money_country_percent AS `channel_actual_rate_percent_influence` /**渠道实收率差异的影响**/ FROM ( SELECT country , pay_channel_type , pay_channel , SUM(CASE WHEN date_range = 'compare_date' THEN product_money_country_percent ELSE NULL END) AS `compare_product_money_country_percent` , SUM(CASE WHEN date_range = 'base_date' THEN product_money_country_percent ELSE NULL END) AS `base_product_money_country_percent` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_rate_country ELSE NULL END) AS `compare_actual_rate_country` , SUM(CASE WHEN date_range = 'base_date' THEN actual_rate_country ELSE NULL END) AS `base_actual_rate_country` , SUM(CASE WHEN date_range = 'compare_date' THEN product_money_channel_percent ELSE NULL END) AS `compare_product_money_channel_percent` /**渠道流水份额**/ , SUM(CASE WHEN date_range = 'base_date' THEN product_money_channel_percent ELSE NULL END) AS `base_product_money_channel_percent` , SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE NULL END) AS `compare_product_money` , SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE NULL END) AS `base_product_money` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_usd_amt ELSE NULL END) / SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE NULL END) AS `compare_actual_rate_country_channel` , SUM(CASE WHEN date_range = 'base_date' THEN actual_usd_amt ELSE NULL END) / SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE NULL END) AS `base_actual_rate_country_channel` FROM ( SELECT date_range , country , pay_channel_type , pay_channel , product_money / SUM(product_money) OVER (PARTITION BY date_range, country) AS product_money_channel_percent /**渠道流水份额**/ , SUM(product_money) OVER (PARTITION BY date_range, country) / SUM(product_money) OVER (PARTITION BY date_range) AS product_money_country_percent /**国家流水份额**/ , SUM(actual_usd_amt) OVER (PARTITION BY date_range, country) / SUM(product_money) OVER (PARTITION BY date_range, country) AS actual_rate_country /**国家实收率**/ , actual_usd_amt , product_money FROM ( SELECT case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end as date_range, country , pay_channel_type , pay_channel , SUM(product_money) AS product_money /**分国家渠道流水**/ , SUM(actual_usd_amt) AS actual_usd_amt /**分国家渠道美金实收金额**/ FROM mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE (logymd between '#{base_start}' and '#{base_end}' or logymd between '#{compare_start}' and '#{compare_end}') and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY country, case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end, pay_channel_type, pay_channel) t1) t2 GROUP BY country, pay_channel_type, pay_channel) t3) t4 group by country",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "logymd"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300320",
    "ds_schema": "ba",
    "set_name": "支付中心指标汇总",
    "set_type": "sql",
    "set_sql": "select ${DYNAMIC_GROUPBY_DIMS}, sum(product_money) as product_money, sum(sum(product_money)) OVER() as total_product_money, sum(actual_usd_amt) as actual_usd_amt, count(distinct roleid) as pay_cnt, sum(if(pay_channel_type = 1, product_money, null)) as third_product_money, sum(if(pay_channel = 'mobapay', product_money, null)) as mp_product_money, sum(sum(if(pay_channel_type = 1, product_money, null))) OVER() as total_third_product_money, sum(sum(if(pay_channel = 'mobapay', product_money, null))) OVER() as total_mp_product_money from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} and ${pay_channel_type} group by ${DYNAMIC_GROUPBY_DIMS} ",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "DYNAMIC_GROUPBY_DIMS",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type",
      "pay_channel_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_channel_type"
      }
    ],
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300321",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率-汇率",
    "set_type": "sql",
    "set_sql": "with t_influence_info as( select currency, new_product_money, compare_product_money, compare_actual_usd_amt,((new_product_money - compare_product_money) / compare_product_money) * (compare_actual_usd_amt / compare_product_money) * (compare_product_money/total_compare_product_money) as `exchange_rate_influence` from ( SELECT currency , sum(compare_product_money) over() as total_compare_product_money, cast(compare_product_money * compare_currency_exchange_rate as decimal(30, 10)) / cast(base_currency_exchange_rate as decimal(30, 10)) AS new_product_money , compare_product_money , compare_actual_usd_amt , base_product_money FROM ( SELECT currency , IF(compare_pay_usd_amt = 0, 0, cast(compare_pay_amt as decimal(30, 10)) / cast(compare_pay_usd_amt as decimal(30, 10))) AS compare_currency_exchange_rate , IF(base_pay_usd_amt = 0, 0, cast(base_pay_amt as decimal(30, 10)) / cast(base_pay_usd_amt as decimal(30, 10))) AS base_currency_exchange_rate , compare_product_money , compare_actual_usd_amt , base_product_money FROM ( SELECT currency , SUM(CASE WHEN date_range = 'compare_date' THEN pay_amt ELSE 0 END) AS `compare_pay_amt` , SUM(CASE WHEN date_range = 'compare_date' THEN pay_usd_amt ELSE 0 END) AS `compare_pay_usd_amt` , SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE 0 END) AS `base_product_money` , SUM(CASE WHEN date_range = 'base_date' THEN pay_amt ELSE 0 END) AS `base_pay_amt` , SUM(CASE WHEN date_range = 'base_date' THEN pay_usd_amt ELSE 0 END) AS `base_pay_usd_amt` , SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE 0 END) AS `compare_product_money` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_usd_amt ELSE 0 END) AS `compare_actual_usd_amt` FROM ( SELECT case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end as date_range, currency , SUM(actual_usd_amt) AS actual_usd_amt , SUM(product_money) AS product_money /**分国家流水**/ , SUM(pay_amt) AS pay_amt , SUM(pay_usd_amt) AS pay_usd_amt FROM mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE (logymd between '#{base_start}' and '#{base_end}' or logymd between '#{compare_start}' and '#{compare_end}') and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY currency, case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end) t1 GROUP BY currency) t2) t3 ) t4 ), t_influence_total as ( SELECT 'total' as currency, ((new_product_money - compare_product_money) / compare_product_money ) * (compare_actual_usd_amt / compare_product_money) as `exchange_rate_influence` FROM ( SELECT SUM(new_product_money) AS new_product_money , SUM(compare_product_money) AS compare_product_money , SUM(compare_actual_usd_amt) AS compare_actual_usd_amt from t_influence_info ) tmpView ) select currency, exchange_rate_influence * 100 as exchange_rate_influence from (( select currency, exchange_rate_influence from t_influence_info) union all ( select currency, exchange_rate_influence from t_influence_total)) as t ",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "logymd"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300322",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率-渠道归因分析",
    "set_type": "sql",
    "set_sql": " SELECT country, pay_channel, channel_product_money_percent_influence * 100 as channel_product_money_percent_influence, channel_actual_rate_percent_influence * 100 as channel_actual_rate_percent_influence, IF(pay_channel_type = 1, channel_product_money_percent_influence * 100, 0) as thrid_channel_product_money_percent_influence, IF(pay_channel_type = 2, channel_product_money_percent_influence * 100, 0) as inside_channel_product_money_percent_influence, IF(pay_channel_type = 1, channel_actual_rate_percent_influence * 100, 0) as thrid_channel_actual_rate_percent_influence, IF(pay_channel_type = 2, channel_actual_rate_percent_influence * 100, 0) as inside_channel_actual_rate_percent_influence FROM( SELECT country , pay_channel_type , pay_channel , base_product_money_channel_percent - compare_product_money_channel_percent AS `product_money_channel_diff` /**渠道流水份额差异**/ , base_actual_rate_country_channel - compare_actual_rate_country_channel AS `actual_rate_diff` /**渠道实收率差异**/ , (base_product_money_channel_percent - compare_product_money_channel_percent) * (compare_actual_rate_country_channel - compare_actual_rate_country) * compare_product_money_country_percent AS `channel_product_money_percent_influence` /**`渠道份额差异的影响`**/ , (base_actual_rate_country_channel - compare_actual_rate_country_channel) * base_product_money_channel_percent * base_product_money_country_percent AS `channel_actual_rate_percent_influence` /**渠道实收率差异的影响**/ FROM ( SELECT country , pay_channel_type , pay_channel , SUM(CASE WHEN date_range = 'compare_date' THEN product_money_country_percent ELSE NULL END) AS `compare_product_money_country_percent` , SUM(CASE WHEN date_range = 'base_date' THEN product_money_country_percent ELSE NULL END) AS `base_product_money_country_percent` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_rate_country ELSE NULL END) AS `compare_actual_rate_country` , SUM(CASE WHEN date_range = 'base_date' THEN actual_rate_country ELSE NULL END) AS `base_actual_rate_country` , SUM(CASE WHEN date_range = 'compare_date' THEN product_money_channel_percent ELSE NULL END) AS `compare_product_money_channel_percent` /**渠道流水份额**/ , SUM(CASE WHEN date_range = 'base_date' THEN product_money_channel_percent ELSE NULL END) AS `base_product_money_channel_percent` , SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE NULL END) AS `compare_product_money` , SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE NULL END) AS `base_product_money` , SUM(CASE WHEN date_range = 'compare_date' THEN actual_usd_amt ELSE NULL END) / SUM(CASE WHEN date_range = 'compare_date' THEN product_money ELSE NULL END) AS `compare_actual_rate_country_channel` , SUM(CASE WHEN date_range = 'base_date' THEN actual_usd_amt ELSE NULL END) / SUM(CASE WHEN date_range = 'base_date' THEN product_money ELSE NULL END) AS `base_actual_rate_country_channel` FROM ( SELECT date_range , country , pay_channel_type , pay_channel , product_money / SUM(product_money) OVER (PARTITION BY date_range, country) AS product_money_channel_percent /**渠道流水份额**/ , SUM(product_money) OVER (PARTITION BY date_range, country) / SUM(product_money) OVER (PARTITION BY date_range) AS product_money_country_percent /**国家流水份额**/ , SUM(actual_usd_amt) OVER (PARTITION BY date_range, country) / SUM(product_money) OVER (PARTITION BY date_range, country) AS actual_rate_country /**国家实收率**/ , actual_usd_amt , product_money FROM ( SELECT case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end as date_range, country , pay_channel_type , pay_channel , SUM(product_money) AS product_money /**分国家渠道流水**/ , SUM(actual_usd_amt) AS actual_usd_amt /**分国家渠道美金实收金额**/ FROM mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE (logymd between '#{base_start}' and '#{base_end}' or logymd between '#{compare_start}' and '#{compare_end}') and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY country, case when logymd BETWEEN '#{base_start}' and '#{base_end}' then 'base_date' else 'compare_date' end, pay_channel_type, pay_channel) t1) t2 GROUP BY country, pay_channel_type, pay_channel) t3) t4",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "logymd"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300323",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率-子渠道tab页",
    "set_type": "sql",
    "set_sql": "WITH t_top10_country AS( SELECT country, total_product_money FROM ( SELECT country, SUM(product_money) AS total_product_money, ROW_NUMBER() OVER ( ORDER BY SUM(product_money) DESC ) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE logymd BETWEEN '#{base_start}' AND '#{base_end}' AND zone_type = 0 AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${country} AND ${region} AND ${bill_country} AND ${sub_pay_channel} AND ${pay_type} GROUP BY country ) AS ranked_data WHERE rn <= 10 ) SELECT country, pay_channel, sub_pay_channel_source, sub_pay_channel, product_money, actual_usd_amt FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND zone_type = 0 AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${region} AND ${bill_country} AND ${sub_pay_channel} AND ${pay_type} AND ('#{is_top10_enabled}' = 'false' or country IN ( SELECT country FROM t_top10_country ))\n",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type",
      "logymd"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "is_top10_enabled"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "is_top10_enabled"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300324",
    "ds_schema": "ba",
    "set_name": "支付中心按国家分组流水top10国家",
    "set_type": "sql",
    "set_sql": "SELECT country, total_product_money FROM( SELECT country, SUM(product_money) AS total_product_money, ROW_NUMBER() OVER ( ORDER BY SUM(product_money) DESC) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY country) AS ranked_data WHERE rn <= 10",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300325",
    "ds_schema": "ba",
    "set_name": "支付中心按国家分下单用户数top10国家",
    "set_type": "sql",
    "set_sql": "SELECT country, pay_cnt FROM( SELECT country, count(distinct roleid) AS pay_cnt, ROW_NUMBER() OVER (ORDER BY count(distinct roleid) DESC) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY country ) AS ranked_data WHERE rn <= 10",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300326",
    "ds_schema": "ba",
    "set_name": "支付中心按账单国家下单用户数top10国家",
    "set_type": "sql",
    "set_sql": " SELECT bill_country, pay_cnt FROM( SELECT bill_country, count(distinct roleid) AS pay_cnt, ROW_NUMBER() OVER (ORDER BY count(distinct roleid) DESC) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY bill_country ) AS ranked_data WHERE rn <= 10 ",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300327",
    "ds_schema": "ba",
    "set_name": "支付中心按账单国家分组流水top10国家",
    "set_type": "sql",
    "set_sql": "SELECT bill_country, total_product_money FROM( SELECT bill_country, SUM(product_money) AS total_product_money, ROW_NUMBER() OVER ( ORDER BY SUM(product_money) DESC) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY bill_country) AS ranked_data WHERE rn <= 10",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300328",
    "ds_schema": "ba",
    "set_name": "支付中心用户来源模块-下单用户数数据集",
    "set_type": "sql",
    "set_sql": "SELECT logymd, pay_user_type, SUM(1) / count(DISTINCT logymd) AS pay_user_cnt, sum(sum(1)) over(PARTITION by logymd) as sum_pay_user_cnt FROM mt_dm.dm_finance_user_channel_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${region} AND ${country} AND ${pay_user_type} AND ${pay_channel_config} GROUP BY logymd, pay_user_type\n",
    "wide_table": "mt_dm.dm_finance_user_channel_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_user_channel_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_user_channel_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "region",
      "country",
      "pay_user_type",
      "pay_channel_config"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_channel_config"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300329",
    "ds_schema": "ba",
    "set_name": "支付中心用户mp页面转化数据集",
    "set_type": "sql",
    "set_sql": "SELECT SUM(CAST(indicator_array[1] AS BIGINT)) AS a1, /**访问次数**/ SUM(CAST(indicator_array[2] AS BIGINT)) AS a2, /**点击商品次数**/ SUM(CAST(indicator_array[3] AS BIGINT)) AS a3, /**点击渠道次数**/ SUM(CAST(indicator_array[4] AS BIGINT)) AS a4 /**支付确认次数**/ FROM mt_ads.ads_decismart_finance_indicator_di a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and event = 'mp_ctr' and ${country} and ${region}",
    "wide_table": "mt_ads.ads_decismart_finance_indicator_di",
    "fact_tables": [
      "mt_ads.ads_decismart_finance_indicator_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_finance_indicator_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "pay_user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "timezone_type",
      "bill_country",
      "sub_pay_channel",
      "pay_type",
      "pay_user_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300330",
    "ds_schema": "ba",
    "set_name": "支付中心用户来源模块-最后下单渠道用户数数据集",
    "set_type": "sql",
    "set_sql": "SELECT logymd, last_pay_channel_yd_config, SUM(1) / count(DISTINCT logymd) AS pay_user_cnt, sum(sum(1)) over(PARTITION by logymd) as sum_pay_user_cnt FROM mt_dm.dm_finance_user_channel_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${region} AND ${country} AND ${pay_user_type} AND ${pay_channel_config} GROUP BY logymd, last_pay_channel_yd_config\n",
    "wide_table": "mt_dm.dm_finance_user_channel_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_user_channel_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_user_channel_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "region",
      "country",
      "pay_user_type",
      "pay_channel_config"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_channel_config"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300331",
    "ds_schema": "ba",
    "set_name": "支付中心用户来源模块复购率数据集",
    "set_type": "sql",
    "set_sql": "SELECT COALESCE(t1.logymd, t2.logymd) AS logymd, t1.mp, t1.web_pag, t1.unipin, t1.unknown, t1.gp, t1.ios, t1.coda, t1.other, t1.sum_pay_user_cnt, t2.repurchase_rate FROM ( SELECT logymd, SUM(IF(first_recall_pay_channel_config = 'mp', pay_user_cnt, NULL)) AS mp, SUM(IF(first_recall_pay_channel_config = 'web_pag', pay_user_cnt, NULL)) AS web_pag, SUM(IF(first_recall_pay_channel_config = 'unipin', pay_user_cnt, NULL)) AS unipin, SUM(IF(first_recall_pay_channel_config = 'unknown', pay_user_cnt, NULL)) AS unknown, SUM(IF(first_recall_pay_channel_config = 'gp', pay_user_cnt, NULL)) AS gp, SUM(IF(first_recall_pay_channel_config = 'ios', pay_user_cnt, NULL)) AS ios, SUM(IF(first_recall_pay_channel_config = 'coda', pay_user_cnt, NULL)) AS coda, SUM(IF(first_recall_pay_channel_config = 'other', pay_user_cnt, NULL)) AS other, max(sum_pay_user_cnt) as sum_pay_user_cnt FROM ( SELECT logymd, first_recall_pay_channel_config, SUM(1) / count(DISTINCT logymd) AS pay_user_cnt, sum(sum(1)) over(PARTITION BY logymd) as sum_pay_user_cnt FROM mt_dm.dm_finance_user_channel_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${region} AND ${country} AND ${pay_user_type} AND ${pay_channel_config} GROUP BY logymd, first_recall_pay_channel_config ) AS tempView GROUP BY logymd ) t1 INNER JOIN ( SELECT logymd, SUM(CASE WHEN first_recall_pay_channel_config <> 'unknown' THEN 1 ELSE 0 END) / SUM(1) AS repurchase_rate FROM mt_dm.dm_finance_user_channel_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${region} AND ${country} AND ${pay_user_type} AND ${pay_channel_config} GROUP BY logymd ) t2 ON t1.logymd = t2.logymd\n",
    "wide_table": "mt_dm.dm_finance_user_channel_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_user_channel_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_user_channel_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "region",
      "country",
      "pay_user_type",
      "pay_channel_config"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_channel_config"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300332",
    "ds_schema": "ba",
    "set_name": "支付中心按一级渠道分组流水top10渠道",
    "set_type": "sql",
    "set_sql": "SELECT pay_channel, total_product_money FROM( SELECT pay_channel, SUM(product_money) AS total_product_money, ROW_NUMBER() OVER (ORDER BY SUM(product_money) DESC) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY pay_channel) AS ranked_data WHERE rn <= 10",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300333",
    "ds_schema": "ba",
    "set_name": "支付中心按一级渠道分下单用户数top10",
    "set_type": "sql",
    "set_sql": "SELECT pay_channel, pay_cnt FROM( SELECT pay_channel, count(distinct roleid) AS pay_cnt, ROW_NUMBER() OVER ( ORDER BY count(distinct roleid) DESC) AS rn FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${country} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} GROUP BY pay_channel) AS ranked_data WHERE rn <= 10",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300334",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率-子渠道处理实收率差异5%",
    "set_type": "sql",
    "set_sql": "select country, pay_channel, sub_pay_channel_source, sub_pay_channel, product_money, actual_usd_amt from mt_dm.dm_finance_role_zone_tz_di a left outer join( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and zone_type = 0 and ${appname} and ${granularity_type} and ${date_type} and ${timezone_type} and ${region} and ${bill_country} and ${sub_pay_channel} and ${pay_type} and ${country} ",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type",
      "country"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300335",
    "ds_schema": "ba",
    "set_name": "离线数据集指标卡带渠道，每日汇总DAU，收入，新增",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_decismart_primary_channel_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${channel} group by date_range",
    "wide_table": "mt_ads.ads_decismart_primary_channel_di",
    "fact_tables": [
      "mt_ads.ads_decismart_primary_channel_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_primary_channel_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300336",
    "ds_schema": "ba",
    "set_name": "经营概览带渠道-纯净新增次、7、30留",
    "set_type": "sql",
    "set_sql": "SELECT date_range AS logymd, region, country, pure_reten_cnt[1] AS pure_reten_day1, IF(pure_reten_cnt[2] IS NOT NULL, pure_reten_cnt[1], NULL) AS pure_reten_day2_total, IF(pure_reten_cnt[4] IS NOT NULL, pure_reten_cnt[1], NULL) AS pure_reten_day7_total, IF(pure_reten_cnt[6] IS NOT NULL, pure_reten_cnt[1], NULL) AS pure_reten_day30_total, pure_reten_cnt[2] AS pure_reten_day2, pure_reten_cnt[4] AS pure_reten_day7, pure_reten_cnt[6] AS pure_reten_day30, NULL AS old_reten_day1, NULL AS old_reten_day2, NULL AS old_reten_day7, NULL AS old_reten_day30, NULL AS old_reten_day2_total, NULL AS old_reten_day7_total, NULL AS old_reten_day30_total, NULL AS pay_reten_cnt_2_total, NULL AS pay_reten_cnt_7_total, NULL AS pay_reten_cnt_30_total, NULL AS pay_reten_cnt_2, NULL AS pay_reten_cnt_7, NULL AS pay_reten_cnt_30, NULL AS register_day1, NULL AS register_day2, NULL AS register_day3, NULL AS register_day7, NULL AS register_day14, NULL AS register_day30, NULL AS register_reten_cnt_2_total, NULL AS register_reten_cnt_7_total, NULL AS register_reten_cnt_30_total, NULL AS register_reten_cnt_2, NULL AS register_reten_cnt_7, NULL AS register_reten_cnt_30 FROM mt_ads.ads_decismart_primary_channel_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel}",
    "wide_table": "mt_ads.ads_decismart_primary_channel_di",
    "fact_tables": [
      "mt_ads.ads_decismart_primary_channel_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_primary_channel_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300337",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集带渠道-分区域活跃、新增、回流数据",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_decismart_primary_channel_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${channel} group by date_range,region",
    "wide_table": "mt_ads.ads_decismart_primary_channel_di",
    "fact_tables": [
      "mt_ads.ads_decismart_primary_channel_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_primary_channel_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300338",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集带渠道-国家分区域",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_decismart_primary_channel_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${channel} group by date_range,region,country",
    "wide_table": "mt_ads.ads_decismart_primary_channel_di",
    "fact_tables": [
      "mt_ads.ads_decismart_primary_channel_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_primary_channel_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300339",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合(剔除刷号)",
    "set_type": "sql",
    "set_sql": " select date_range as logymd ${pushdown_dims_exclude_logymd}, sum(active_cnt) / substr(logymd, 9, 2) as active_cnt_month, sum(active_cnt_period) as active_cnt_period, sum(pay_cnt_period) as pay_cnt_period, sum(active_cnt_90days) as active_cnt_90days, sum(vaild_user_cnt) as vaild_user_cnt, sum(vaild_user_online_dur) as vaild_user_online_dur, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(online_dur) as online_dur, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_cnt_total) as register_cnt_total, sum(pay_amt_exrate) as pay_amt_exrate, sum(actual_pay_amt) as actual_pay_amt, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and user_type = 2 and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by date_range,logymd ${pushdown_dims_exclude_logymd}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "pushdown_dims_exclude_logymd",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims_exclude_logymd"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300340",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存ltv(剔刷号)",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[30] as register_charge_amt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and user_type = 2 and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "user_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300341",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存ltv(zgame全量)",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[30] as register_charge_amt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and user_type = 1 and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} ",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "user_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300342",
    "ds_schema": "ba",
    "set_name": "体验概览-匹配体验&战场环境",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, successcnt_match_time_fm, battlecnt_match_time_fm, myth_user_cnt_fz, myth_user_cnt_total_fm, totalmatchtime_match_time_fm, battlecnt_match_time_fm_origin, not_dominating_cnt_fz, leading_game_cnt_fm, battle_success_fz, match_success_fm, battle_warmcnt_fz, total_battle_cnt_warm_fm, win_achieve_fz, win_achieve_fm, road_good_fz, road_good_fm, deep_ai_rollback_fz, deep_ai_rollback_fm, battle_report_abuse_cnt, day_battle_cnt_surr_fm, battle_judge_abuse_succ_cnt, battle_report_violation_cnt, battle_judge_violation_succ_cnt, battle_complaint_violation_cnt, forbidden_fz, forbidden_fm from mt_ads.ads_decismart_exp_match_battle_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and zone = '1' and ${date_type} and ${country} and ${region} and ${pvptype} and ${matchid}",
    "wide_table": "mt_ads.ads_decismart_exp_match_battle_di",
    "fact_tables": [
      "mt_ads.ads_decismart_exp_match_battle_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_exp_match_battle_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "pvptype",
      "matchid"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pvptype"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300343",
    "ds_schema": "ba",
    "set_name": "收入分析cube表数据集区域",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, sum(register_dur) as register_dur, sum(2usd_pay_cnt) as 2usd_pay_cnt, sum(2usd_pay_cnt * substr(logymd, 9, 2)) as 2usd_pay_cnt_month, sum(actual_pay_amt) as actual_pay_amt, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt, sum(active_cnt) as active_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(his_pay_active_cnt) as his_pay_active_cnt, sum(first_pay_cnt) as first_pay_cnt, sum(add_diamond_amt) as add_diamond_amt, sum(sub_diamond_amt) as sub_diamond_amt, sum(add_diamond_email_amt) as add_diamond_email_amt from mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur} group by date_range,region",
    "wide_table": "mt_ads.ads_decismart_pay_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "amt_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "grouping_name"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "amt_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "register_dur"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300344",
    "ds_schema": "ba",
    "set_name": "收入分析cube表数据集国家",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, country, sum(register_dur) as register_dur, sum(2usd_pay_cnt) as 2usd_pay_cnt, sum(2usd_pay_cnt * substr(logymd, 9, 2)) as 2usd_pay_cnt_month, sum(actual_pay_amt) as actual_pay_amt, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt, sum(active_cnt) as active_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(his_pay_active_cnt) as his_pay_active_cnt, sum(first_pay_cnt) as first_pay_cnt, sum(add_diamond_amt) as add_diamond_amt, sum(sub_diamond_amt) as sub_diamond_amt, sum(add_diamond_email_amt) as add_diamond_email_amt from mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur} group by date_range,country",
    "wide_table": "mt_ads.ads_decismart_pay_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "amt_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "grouping_name"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "amt_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "register_dur"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300345",
    "ds_schema": "ba",
    "set_name": "收入分析cube表数据集指标汇总",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(2usd_pay_cnt) as 2usd_pay_cnt, sum(2usd_pay_cnt * substr(logymd, 9, 2)) as 2usd_pay_cnt_month, sum(actual_pay_amt) as actual_pay_amt, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt, sum(active_cnt) as active_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(his_pay_active_cnt) as his_pay_active_cnt, sum(first_pay_cnt) as first_pay_cnt, sum(add_diamond_amt) as add_diamond_amt, sum(sub_diamond_amt) as sub_diamond_amt, sum(add_diamond_email_amt) as add_diamond_email_amt from mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur} group by date_range ${pushdown_dims}",
    "wide_table": "mt_ads.ads_decismart_pay_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "placeholders": [
      "pushdown_dims",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "amt_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "grouping_name"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "amt_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "register_dur"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300359",
    "ds_schema": "ba",
    "set_name": "离线卡牌PRO按DAU排序渠道TOP3",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( select logymd, channel, sum(active_cnt) as active_cnt from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${network} and ${user_type} group by logymd, channel), ranked_channels AS( SELECT channel, avg(active_cnt) AS active_cnt, ROW_NUMBER() OVER( ORDER BY avg(active_cnt) DESC) AS channel_rank FROM base_data GROUP BY channel) SELECT channel, active_cnt FROM ranked_channels where channel_rank <= 3",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "network",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300360",
    "ds_schema": "ba",
    "set_name": "支付中心用户来源桑基图",
    "set_type": "sql",
    "set_sql": "SELECT source_node, target_node, node_lelvel, edge_value, ratio FROM ( SELECT pay_user_type AS source_node, last_pay_channel_yd_config AS target_node, 1 AS node_lelvel, count(1) AS edge_value, count(1) / SUM(COUNT(1)) OVER( PARTITION BY pay_user_type ) * 100 AS ratio FROM mt_dm.dm_finance_user_channel_tz_di a WHERE ${logymd} AND appname = 'mlbb' AND granularity_type = 'role' AND date_type = 'daily' AND timezone_type = 0 AND ${country} AND ${pay_channel_config} GROUP BY pay_user_type, last_pay_channel_yd_config UNION ALL SELECT last_pay_channel_yd_config AS source_node, pay_channel_config AS target_node, 2 AS node_lelvel, count(1) AS edge_value, count(1) / SUM(COUNT(1)) OVER( PARTITION BY last_pay_channel_yd_config ) * 100 AS ratio FROM mt_dm.dm_finance_user_channel_tz_di a WHERE ${logymd} AND appname = 'mlbb' AND granularity_type = 'role' AND date_type = 'daily' AND timezone_type = 0 AND ${country} AND ${pay_channel_config} GROUP BY last_pay_channel_yd_config, pay_channel_config UNION ALL SELECT pay_channel_config AS source_node, first_recall_pay_channel_config AS target_node, 3 AS node_level, count(1) AS edge_value, count(1) / SUM(COUNT(1)) OVER( PARTITION BY pay_channel_config ) * 100 AS ratio FROM mt_dm.dm_finance_user_channel_tz_di a WHERE ${logymd} AND appname = 'mlbb' AND granularity_type = 'role' AND date_type = 'daily' AND timezone_type = 0 AND ${country} AND ${pay_channel_config} GROUP BY pay_channel_config, first_recall_pay_channel_config ) t ORDER BY node_lelvel ASC, source_node ASC, edge_value ASC",
    "wide_table": "mt_dm.dm_finance_user_channel_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_user_channel_tz_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_dm.dm_finance_user_channel_tz_di"
    ],
    "placeholders": [
      "logymd",
      "country",
      "pay_channel_config"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_channel_config"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "timezone_type",
      "region",
      "bill_country",
      "sub_pay_channel"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300361",
    "ds_schema": "ba",
    "set_name": "观星台年度报告数据集",
    "set_type": "sql",
    "set_sql": "SELECT logyear AS year, user_nick AS user, totalusagedays AS totalUsageDays, totalpageviews AS totalPageViews, totalpagecount AS totalPageCount, firstlogindate AS firstLoginDate, firstviewappname AS firstViewAppName, firstviewpagename AS firstViewPageName, mostviewedappname AS mostViewedAppName, mostopenedpagename AS mostOpenedPageName, mostopenedpagecount AS mostOpenedPageCount, busiestday AS busiestDay, busiestdaypages AS busiestDayPages, DATE_FORMAT(latestviewfulltime, '%m-%d %H:%i') AS latestViewTime, latestviewpagename AS latestViewPageName, mostviewedtimehour AS mostViewedTimeHour, aiUsageCount FROM mt_ads.ads_decismart_annual_report_info WHERE logyear = '2025' and ${user_nick}",
    "wide_table": "mt_ads.ads_decismart_annual_report_info",
    "fact_tables": [
      "mt_ads.ads_decismart_annual_report_info"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_annual_report_info"
    ],
    "placeholders": [
      "user_nick"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_nick"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300362",
    "ds_schema": "ba",
    "set_name": "支付中心创角国家选中国家右侧图",
    "set_type": "sql",
    "set_sql": "WITH sum_country_product_money AS ( SELECT date_range AS logymd, SUM(product_money) AS sum_country_product_money FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND zone_type = 0 AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${country} AND ${region} AND ${bill_country} AND ${sub_pay_channel} AND ${pay_type} GROUP BY date_range ), product_money AS ( SELECT date_range AS logymd, pay_channel_type, pay_channel, country AS linkage_country, bill_country, pay_type, roleid, product_money FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND zone_type = 0 AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${country} AND ${region} AND ${bill_country} AND ${sub_pay_channel} AND ${pay_type} ) SELECT a.logymd, pay_channel_type, pay_channel, a.linkage_country AS country, bill_country, pay_type, roleid, product_money, b.sum_country_product_money FROM product_money a LEFT JOIN sum_country_product_money b ON a.logymd = b.logymd WHERE ${linkage_country}\n",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "country",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type",
      "linkage_country"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "linkage_country"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300363",
    "ds_schema": "ba",
    "set_name": "实时趋势图——回流",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, SUM(point_cnt) AS point_cnt, SUM(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point AS original_point, MAX(point) OVER ( PARTITION BY logymd, FLOOR(point / 12) ) AS max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_recurring a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} ) AS tempView GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_recurring",
    "fact_tables": [
      "mt_ads_realtime.realtime_recurring"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_recurring",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300364",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "SELECT date_range AS date_range ${pushdown_dims}, SUM(register_cnt) AS register_cnt, SUM(pure_register_cnt) AS pure_register_cnt, SUM(active_cnt) AS active_cnt, SUM(active_cnt_30days) AS active_cnt_30days, SUM(pay_cnt) AS pay_cnt, SUM(pay_amt) AS pay_amt, SUM(active_pay_30d_cnt) AS active_pay_30d_cnt, SUM(active_register_pay_30d_cnt) AS active_register_pay_30d_cnt, SUM(active_register_30d_cnt) AS active_register_30d_cnt, SUM(recurring_cnt_30days) AS recurring_cnt_30days, SUM(nologin_cnt_30days) AS nologin_cnt_30days, SUM(register_reten_cnt[1]) AS register_day1, SUM(register_reten_cnt[2]) AS register_day2, SUM(register_reten_cnt[3]) AS register_day3, SUM(register_reten_cnt[4]) AS register_day7, SUM(register_reten_cnt[5]) AS register_day14, SUM(register_reten_cnt[6]) AS register_day30, SUM(recurring_reten_cnt[1]) AS recurring_day1, SUM(recurring_reten_cnt[2]) AS recurring_day2, SUM(recurring_reten_cnt[3]) AS recurring_day3, SUM(recurring_reten_cnt[4]) AS recurring_day7, SUM(recurring_reten_cnt[5]) AS recurring_day14, SUM(recurring_reten_cnt[6]) AS recurring_day30, SUM(pure_reten_cnt[1]) AS pure_reten_day1, SUM(pure_reten_cnt[2]) AS pure_reten_day2, SUM(pure_reten_cnt[4]) AS pure_reten_day7, SUM(pure_reten_cnt[6]) AS pure_reten_day30, SUM(old_reten_cnt[1]) AS old_reten_day1, SUM(old_reten_cnt[2]) AS old_reten_day2, SUM(old_reten_cnt[4]) AS old_reten_day7, SUM(old_reten_cnt[6]) AS old_reten_day30, SUM(online_dur) AS online_dur FROM mt_ads.ads_gamebi_roger_primary_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} GROUP BY date_range ${pushdown_dims}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300365",
    "ds_schema": "ba",
    "set_name": "支付中心维度拆解-实收率-子渠道tab页",
    "set_type": "sql",
    "set_sql": "SELECT country, b.country_name as country_cn, pay_channel, sub_pay_channel_source, sub_pay_channel, product_money, actual_usd_amt FROM mt_dm.dm_finance_role_zone_tz_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code, country_name FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND zone_type = 0 AND ${appname} AND ${granularity_type} AND ${date_type} AND ${timezone_type} AND ${region} AND ${bill_country} AND ${sub_pay_channel} AND ${pay_type} AND ${country}\n",
    "wide_table": "mt_dm.dm_finance_role_zone_tz_di",
    "fact_tables": [
      "mt_dm.dm_finance_role_zone_tz_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dm.dm_finance_role_zone_tz_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "timezone_type",
      "region",
      "bill_country",
      "sub_pay_channel",
      "pay_type",
      "country"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "timezone_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "bill_country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "is_top10_enabled"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "is_top10_enabled"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300366",
    "ds_schema": "ba",
    "set_name": "mlbb-实时概览-二级指标：网络满足率和匹配成功率",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, SUM(IF(event = 'network_fz', point_cnt, NULL)) AS network_fz_day_cnt, SUM(IF(event = 'network_fm', point_cnt, NULL)) AS network_fm_day_cnt, SUM(IF(event = 'match_fz', point_cnt, NULL)) AS match_fz_day_cnt, SUM(IF(event = 'match_fm', point_cnt, NULL)) AS match_fm_day_cnt FROM mt_ads_realtime.ads_mlbb_realtime_batch_data_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND zone_type = 1 GROUP BY logymd, point\n",
    "wide_table": "mt_ads_realtime.ads_mlbb_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_mlbb_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_mlbb_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300367",
    "ds_schema": "ba",
    "set_name": "mlbb-实时概览-指标汇总：网络满足率和匹配成功率\n",
    "set_type": "sql",
    "set_sql": "SELECT region, country, SUM(IF(event = 'network_fz', point_cnt, NULL)) AS network_fz_day_cnt, SUM(IF(event = 'network_fm', point_cnt, NULL)) AS network_fm_day_cnt, SUM(IF(event = 'match_fz', point_cnt, NULL)) AS match_fz_day_cnt, SUM(IF(event = 'match_fm', point_cnt, NULL)) AS match_fm_day_cnt FROM mt_ads_realtime.ads_mlbb_realtime_batch_data_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND zone_type = 1 GROUP BY region, country\n",
    "wide_table": "mt_ads_realtime.ads_mlbb_realtime_batch_data_di",
    "fact_tables": [
      "mt_ads_realtime.ads_mlbb_realtime_batch_data_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_mlbb_realtime_batch_data_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300368",
    "ds_schema": "ba",
    "set_name": "离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "SELECT date_range AS logymd, SUM(register_cnt) AS register_cnt, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt, SUM(recurring_cnt_30days) AS recurring_cnt_30days, SUM(pay_cnt) AS pay_cnt, SUM(online_dur) AS online_dur, SUM(register_cnt_total) AS register_cnt_total FROM mt_ads.ads_gamebi_roger_primary_di_us a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} AND ${sub_channel} GROUP BY date_range",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di_us",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di_us"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di_us",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel",
      "sub_channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300369",
    "ds_schema": "ba",
    "set_name": "含美区数据离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": "SELECT logymd, b.region AS region, a.country AS country, SUM(register_cnt) AS register_cnt, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt, SUM(recurring_cnt_30days) AS recurring_cnt_30days FROM mt_ads.ads_gamebi_roger_primary_di_us a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} GROUP BY logymd, region, country",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di_us",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di_us"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di_us",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300370",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域活跃回流数据",
    "set_type": "sql",
    "set_sql": "SELECT logymd, b.region AS region, SUM(register_cnt) AS register_cnt, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt, SUM(recurring_cnt_30days) AS recurring_cnt_30days FROM mt_ads.ads_gamebi_roger_primary_di_us a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} GROUP BY logymd, region\n",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di_us",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di_us"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di_us",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300371",
    "ds_schema": "ba",
    "set_name": "实时指标卡——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT point, SUM(online_num) AS online_num, SUM(online_num) AS pcu, SUM(SUM(online_num)) OVER () / (MAX(point) OVER() + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY point",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300372",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——pcu/acu",
    "set_type": "sql",
    "set_sql": "select region, Max(online_num) as pcu, SUM(online_num) / (MAX(point) + 1) AS acu from ( SELECT region, point, sum(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_us_test WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY region, point ) t group by region\n",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_test"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_test"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300373",
    "ds_schema": "ba",
    "set_name": "实时分国家数据—pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT country, Max(online_num) as pcu, SUM(online_num) / (MAX(point) + 1) AS acu from ( SELECT country, point, sum(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_us_test WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country, point ) t group by country\n",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_test"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_test"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300374",
    "ds_schema": "ba",
    "set_name": "实时指标卡——收入",
    "set_type": "sql",
    "set_sql": "SELECT country, region, MAX(day_amt) AS day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND country <> 'us_compliance' GROUP BY country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300375",
    "ds_schema": "ba",
    "set_name": "实时趋势图——收入",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, country, region, SUM(point_amt) AS point_amt, SUM(day_amt) AS day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND country <> 'us_compliance' GROUP BY logymd, point, country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300376",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——收入",
    "set_type": "sql",
    "set_sql": "SELECT country, region, MAX(day_amt) AS day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND country <> 'us_compliance'  GROUP BY country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300377",
    "ds_schema": "ba",
    "set_name": "实时分国家数据——收入",
    "set_type": "sql",
    "set_sql": "SELECT logymd ${pushdown_dims}, MAX(day_amt) AS day_amt FROM mt_ads_realtime.realtime_charge a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND country <> 'us_compliance' GROUP BY logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims",
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300378",
    "ds_schema": "ba",
    "set_name": "实时指标卡——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT point, SUM(online_num) AS online_num, SUM(online_num) AS pcu, SUM(SUM(online_num)) OVER () / (MAX(point) OVER() + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_mobile WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND country <> 'us_compliance' AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY point",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_mobile",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300379",
    "ds_schema": "ba",
    "set_name": "实时趋势图——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, CASE WHEN point = MAX(point) OVER(PARTITION BY logymd) AND sum(online_num) = 0 THEN NULL ELSE sum(online_num) END AS online_num, max(pcu) AS pcu, avg(acu) AS acu FROM ( WITH t AS( SELECT logymd, point, country, region , SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_us_mobile WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND country <> 'us_compliance' AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point), t_pcu AS ( SELECT logymd, point, SUM(online_num) AS online_num , MAX(SUM(online_num)) OVER (PARTITION BY logymd ORDER BY point) AS pcu , AVG(SUM(online_num)) OVER (PARTITION BY logymd ORDER BY point) AS acu FROM t GROUP BY logymd, point), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point ) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu , online_num_acu / (point + 1) AS acu FROM ( SELECT *, max(pcu) OVER (PARTITION BY logymd ORDER BY point) AS max_pcu , sum(online_num) OVER (PARTITION BY logymd ORDER BY point) AS online_num_acu FROM ( SELECT COALESCE(t_pcu.logymd, t_incr.logymd) AS logymd , COALESCE(t_pcu.point, t_incr.point) AS point , COALESCE(t_pcu.online_num, null) AS online_num , COALESCE(t_pcu.pcu, null) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point ) t ) t ) SELECT logymd, point, online_num, pcu, acu FROM t_all WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT_EACH}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) ORDER BY logymd, point ) as tmp GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_mobile",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "dim_tables": [
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile",
      "mt_dim.dim_point"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300380",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT region, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_test WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND country <> 'us_compliance' AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY region",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_test"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_test"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300381",
    "ds_schema": "ba",
    "set_name": "实时分国家数据—pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT country, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_mobile WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND country <> 'us_compliance' AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_mobile",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300382",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——收入",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_amt) AS point_amt, sum(CASE WHEN original_point = max_point_in_hour THEN day_amt ELSE 0 END) AS day_amt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_amt, day_amt FROM mt_ads_realtime.realtime_charge a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and country <> 'us_compliance' and ${region} ) AS tempView GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300383",
    "ds_schema": "ba",
    "set_name": "实时指标卡——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT MAX(online_num) AS online_num, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_mobile WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND country <> 'us_compliance' AND ${region} AND ${definition_type} AND ${grouping_name}",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_mobile",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "placeholders": [
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300384",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——pcu/acu",
    "set_type": "sql",
    "set_sql": "WITH t AS( SELECT logymd, point, country, region , SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_us_mobile WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND country <> 'us_compliance' AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point), t_pcu AS( SELECT logymd, point, SUM(online_num) AS online_num , MAX(SUM(online_num)) OVER(PARTITION BY logymd ORDER BY point) AS pcu , AVG(SUM(online_num)) OVER (PARTITION BY logymd ORDER BY point) AS acu FROM t GROUP BY logymd, point), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu , online_num_acu / (point + 1) AS acu FROM ( SELECT *, max(pcu) OVER (PARTITION BY logymd ORDER BY point) AS max_pcu , sum(online_num) OVER (PARTITION BY logymd ORDER BY point) AS online_num_acu FROM ( SELECT COALESCE(t_pcu.logymd, t_incr.logymd) AS logymd , COALESCE(t_pcu.point, t_incr.point) AS point , COALESCE(t_pcu.online_num, 0) AS online_num , COALESCE(t_pcu.pcu, 0) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point ) t ) t ) SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN online_num ELSE 0 END) AS online_num, sum(CASE WHEN original_point = max_point_in_hour THEN pcu ELSE 0 END) AS pcu, sum(CASE WHEN original_point = max_point_in_hour THEN acu ELSE 0 END) AS acu FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, MAX(online_num) OVER (PARTITION BY logymd, FLOOR(point / 12)) as online_num, pcu, acu FROM t_all WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT_EACH}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512))) AS tempView GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_us_mobile",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "dim_tables": [
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_us_mobile",
      "mt_dim.dim_point"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300385",
    "ds_schema": "ba",
    "set_name": "移动端分区域汇总",
    "set_type": "sql",
    "set_sql": "SELECT COALESCE(t1.country, t2.country, t3.country) AS country, COALESCE(t1.region, t2.region, t3.region) AS region, t1.day_cnt AS login_day_cnt, t2.day_amt AS charge_day_amt, t3.day_cnt AS create_role_day_cnt FROM( SELECT country, region, max(day_cnt) as day_cnt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt FROM mt_ads_realtime.realtime_login) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country}  and country <> 'us_compliance' AND ${region} GROUP BY country, region ) t1 FULL JOIN ( SELECT country, region, max(day_amt) as day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} and country <> 'us_compliance' AND ${region} GROUP BY country, region ) t2 ON t1.country = t2.country AND t1.region = t2.region FULL JOIN ( SELECT country, region, max(day_cnt) as day_cnt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt FROM mt_ads_realtime.realtime_create_role) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} and country <> 'us_compliance' AND ${region} GROUP BY country, region ) t3 ON (t1.country = t3.country AND t1.region = t3.region) OR (t2.country = t3.country AND t2.region = t3.region)",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300386",
    "ds_schema": "ba",
    "set_name": "移动端国家分区域",
    "set_type": "sql",
    "set_sql": "WITH login_data AS( select country, max(day_cnt) as login_day_cnt from mt_ads_realtime.realtime_login a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and country <> 'us_compliance' and ${region} group by country ), charge_data AS ( select country, max(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and country <> 'us_compliance' and ${region} group by country ), create_role_data AS ( select country, max(day_cnt) as create_role_day_cnt from mt_ads_realtime.realtime_create_role a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and country <> 'us_compliance' and ${region} group by country ), recurring_data AS ( select country, max(day_cnt) as recurring_day_cnt from mt_ads_realtime.realtime_recurring a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and country <> 'us_compliance' and ${region} group by country ), online_data AS ( SELECT country, max(online_num) AS pcu, ROUND(sum(online_num) / (max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_mobile WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} and country <> 'us_compliance' AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country ) SELECT COALESCE(a.country, b.country, c.country, d.country, e.country) AS country, a.login_day_cnt, b.charge_day_amt, c.create_role_day_cnt, d.recurring_day_cnt, e.pcu, e.acu FROM login_data a FULL JOIN charge_data b ON a.country = b.country FULL JOIN create_role_data c ON COALESCE(a.country, b.country) = c.country FULL JOIN recurring_data d ON COALESCE(a.country, b.country, c.country) = d.country FULL JOIN online_data e ON COALESCE(a.country, b.country, c.country, d.country) = e.country ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_online_cube_view_us_mobile"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_online_cube_view_us_mobile",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "grouping_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300387",
    "ds_schema": "ba",
    "set_name": "国家概览一级指标",
    "set_type": "sql",
    "set_sql": "%{'rollUpTotalSQL'.equals(#params.sqlType)  ? 'SELECT substr(date_range, 1, 7) AS logymd, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt FROM mt_ads.ads_gamebi_roger_primary_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND date_type = ''daily'' AND ${country} GROUP BY date_range, logymd' : 'SELECT substr(date_range, 1, 7) AS logymd, country, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt FROM mt_ads.ads_gamebi_roger_primary_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND date_type = ''daily'' AND ${country} GROUP BY date_range, logymd, country'}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "country"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_month_logymd",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "date_type",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300388",
    "ds_schema": "ba",
    "set_name": "实时趋势图——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, CASE WHEN point = MAX(point) OVER( PARTITION BY logymd ) AND SUM(online_num) = 0 THEN NULL ELSE SUM(online_num) END AS online_num, MAX(pcu) AS pcu, avg(acu) AS acu FROM ( WITH t AS( SELECT logymd, point, country, region, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point ), t_pcu AS ( SELECT logymd, point, SUM(online_num) AS online_num, MAX(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS pcu, AVG(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS acu FROM t GROUP BY logymd, point ), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point ) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu, online_num_acu / (point + 1) AS acu FROM ( SELECT *, MAX(pcu) OVER ( PARTITION BY logymd ORDER BY point ) AS max_pcu, SUM(online_num) OVER ( PARTITION BY logymd ORDER BY point ) AS online_num_acu FROM ( SELECT MAX(COALESCE(t_pcu.logymd, t_incr.logymd)) AS logymd, MAX(COALESCE(t_pcu.point, t_incr.point)) AS point, MAX(COALESCE(t_pcu.online_num, NULL)) AS online_num, MAX(COALESCE(t_pcu.pcu, NULL)) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point GROUP BY t_pcu.point ) t ) t ) SELECT logymd, point, SUM(CASE WHEN original_point = max_point_in_hour THEN online_num ELSE 0 END) AS online_num, SUM(CASE WHEN original_point = max_point_in_hour THEN pcu ELSE 0 END) AS pcu, SUM(CASE WHEN original_point = max_point_in_hour THEN acu ELSE 0 END) AS acu FROM ( SELECT logymd, FLOOR(point / 12) AS point, point AS original_point, MAX(point) OVER ( PARTITION BY logymd, FLOOR(point / 12) ) AS max_point_in_hour, MAX(online_num) OVER ( PARTITION BY logymd, FLOOR(point / 12) ) AS online_num, pcu, acu FROM t_all WHERE point <= ( SELECT IF(${IS_USE_CURRENT_POINT_EACH}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) ) AS tempView GROUP BY logymd, point ) AS tmp GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view"
    ],
    "dim_tables": [
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view",
      "mt_dim.dim_point"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "definition_type",
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300389",
    "ds_schema": "ba",
    "set_name": "基础版实时概览指标卡-DAU、新增玩家数、收入金额、充值玩家数",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, channel, MAX(IF(event = 'active_cnt', day_cnt, NULL)) AS active_cnt, MAX(IF(event = 'pay_amt', day_cnt, NULL)) AS pay_amt, MAX(IF(event = 'pay_cnt', day_cnt, NULL)) AS pay_cnt, MAX(IF(event = 'register_cnt', day_cnt, NULL)) AS register_cnt, MAX(IF(event = 'online_time', day_cnt, NULL)) AS online_time, MAX(IF(event = 'register_reten2', day_cnt, NULL)) AS register_reten2, MAX(IF(event = 'register_cnt_yd', day_cnt, NULL)) AS register_cnt_yd, MAX(IF(event = 'register_reten3', day_cnt, NULL)) AS register_reten3, MAX(IF(event = 'register_cnt_3d', day_cnt, NULL)) AS register_cnt_3d, MAX(IF(event = 'register_reten7', day_cnt, NULL)) AS register_reten7, MAX(IF(event = 'register_cnt_7d', day_cnt, NULL)) AS register_cnt_7d, MAX(IF(event = 'online_num', point_cnt, NULL)) AS pcu, MAX(IF(event = 'online_num', point_cnt, NULL)) AS acu FROM mt_ads_realtime.ads_realtime_batch_data_basic_di a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND zone_type = 1 AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '+08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '+08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '+08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_basic_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_basic_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_basic_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300390",
    "ds_schema": "ba",
    "set_name": "基础版实时概览指标卡-PCU&ACU",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, region, country, channel, MAX(point_cnt) AS pcu, MAX(point_cnt) AS acu FROM mt_ads_realtime.ads_realtime_batch_data_basic_di a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND zone_type = 1 AND event = 'online_num' AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '+08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '+08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '+08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, point, region, country, channel\n",
    "wide_table": "mt_ads_realtime.ads_realtime_batch_data_basic_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_batch_data_basic_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_batch_data_basic_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300400",
    "ds_schema": "ba",
    "set_name": "mcgg实时概览付费率",
    "set_type": "sql",
    "set_sql": "WITH t_dau_view AS( SELECT logymd, point, SUM(point_cnt) AS point_active_cnt, SUM(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_login a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${user_type} GROUP BY logymd, point ), t_charge_cnt_view AS( SELECT logymd, point, SUM(point_cnt) AS point_pay_cnt, SUM(day_cnt) AS pay_cnt FROM mt_ads_realtime.realtime_charge_cnt a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${user_type} GROUP BY logymd, point ) SELECT COALESCE(dau.logymd, charge_cnt.logymd) AS logymd, COALESCE(dau.point, charge_cnt.point) AS point, point_active_cnt, active_cnt, point_pay_cnt, pay_cnt FROM t_charge_cnt_view charge_cnt FULL JOIN t_dau_view dau ON charge_cnt.logymd = dau.logymd AND charge_cnt.point = dau.point",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge_cnt"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge_cnt",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "user_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300401",
    "ds_schema": "ba",
    "set_name": "基础版实时-dau指标卡",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, channel, MAX(day_cnt) AS day_cnt FROM mt_ads_realtime.realtime_basic_login a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300402",
    "ds_schema": "ba",
    "set_name": "基础版实时-dau趋势图",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, country, region, channel, SUM(point_cnt) AS point_cnt, SUM(day_cnt) AS day_cnt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, channel, point_cnt, day_cnt FROM mt_ads_realtime.realtime_basic_login ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY logymd, point, country, region, channel",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300403",
    "ds_schema": "ba",
    "set_name": "基础版实时-新增玩家数指标卡",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, channel, MAX(day_cnt) AS day_cnt FROM mt_ads_realtime.realtime_basic_create_role a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel",
    "wide_table": "mt_ads_realtime.realtime_basic_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_create_role",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300404",
    "ds_schema": "ba",
    "set_name": "基础版实时-新增玩家数趋势图",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, country, region, channel, SUM(point_cnt) AS point_cnt, SUM(day_cnt) AS day_cnt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, channel, point_cnt, day_cnt FROM mt_ads_realtime.realtime_basic_create_role ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY logymd, point, country, region, channel",
    "wide_table": "mt_ads_realtime.realtime_basic_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_create_role",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300405",
    "ds_schema": "ba",
    "set_name": "基础版实时-收入金额指标卡",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, channel, MAX(day_amt) AS day_amt FROM mt_ads_realtime.realtime_basic_charge a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel",
    "wide_table": "mt_ads_realtime.realtime_basic_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300406",
    "ds_schema": "ba",
    "set_name": "基础版实时-arpu指标卡",
    "set_type": "sql",
    "set_sql": " WITH t_dau_view AS( SELECT country, region, channel, MAX(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_basic_login a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY country, region, channel ), t_charge_view AS( SELECT country, region, channel, MAX(day_amt) AS pay_amt FROM mt_ads_realtime.realtime_basic_charge a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY country, region, channel ) SELECT COALESCE(dau.country, charge.country) AS country, COALESCE(dau.region, charge.region) AS region, COALESCE(dau.channel, charge.channel) AS channel, pay_amt, active_cnt FROM t_charge_view charge FULL JOIN t_dau_view dau ON charge.country = dau.country AND charge.region = dau.region AND charge.channel = dau.channel",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300407",
    "ds_schema": "ba",
    "set_name": "基础版实时-留存指标卡",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, channel, MAX(retention_cnt_arr[1]) AS login_day_cnt, MAX(IF(retention_cnt_arr[1] IS NULL, 0, register_cnt_arr[1])) AS create_role_day_cnt, MAX(retention_cnt_arr[2]) AS login_day_cnt_3d, MAX(IF(retention_cnt_arr[2] IS NULL, 0, register_cnt_arr[2])) AS create_role_day_cnt_3d, MAX(retention_cnt_arr[6]) AS login_day_cnt_7d, MAX(IF(retention_cnt_arr[6] IS NULL, 0, register_cnt_arr[6])) AS create_role_day_cnt_7d, MAX(retention_cnt_arr[29]) AS login_day_cnt_30d, MAX(IF(retention_cnt_arr[29] IS NULL, 0, register_cnt_arr[29])) AS create_role_day_cnt_30d FROM mt_ads_realtime.realtime_basic_create_role_retention a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel\n",
    "wide_table": "mt_ads_realtime.realtime_basic_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_create_role_retention",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300408",
    "ds_schema": "ba",
    "set_name": "基础版实时-pcu&acu指标卡",
    "set_type": "sql",
    "set_sql": "SELECT MAX(online_num) AS online_num, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM ( SELECT logymd, point, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_basic_online a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY logymd, point ) t\n",
    "wide_table": "mt_ads_realtime.realtime_basic_online",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_online"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_online",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300409",
    "ds_schema": "ba",
    "set_name": "基础版实时-收入金额趋势图",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, country, region, channel, SUM(point_amt) AS point_amt, SUM(day_amt) AS day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, channel, point_amt, day_amt FROM mt_ads_realtime.realtime_basic_charge ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY logymd, point, country, region, channel",
    "wide_table": "mt_ads_realtime.realtime_basic_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300410",
    "ds_schema": "ba",
    "set_name": "基础版实时-arpu趋势图",
    "set_type": "sql",
    "set_sql": "WITH t_dau_view AS( SELECT logymd, point, SUM(point_cnt) AS dau_point_cnt, SUM(day_cnt) AS dau_day_cnt FROM mt_ads_realtime.realtime_basic_login a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY logymd, point ), t_charge_view AS( SELECT logymd, point, SUM(point_amt) AS charge_point_amt, SUM(day_amt) AS charge_day_amt FROM mt_ads_realtime.realtime_basic_charge a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY logymd, point ) SELECT COALESCE(dau.logymd, charge.logymd) AS logymd, COALESCE(dau.point, charge.point) AS point, charge_point_amt as point_pay_amt, dau_point_cnt as point_active_cnt, charge_day_amt as pay_amt, dau_day_cnt as active_cnt FROM t_charge_view charge FULL JOIN t_dau_view dau ON charge.logymd = dau.logymd AND charge.point = dau.point",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300411",
    "ds_schema": "ba",
    "set_name": "基础版实时-留存趋势图",
    "set_type": "sql",
    "set_sql": "SELECT logymd, country, region, channel, point, retention_cnt_arr[1] AS login_day_cnt, IF(retention_cnt_arr[1] IS NULL, 0, register_cnt_arr[1]) AS create_role_day_cnt, retention_cnt_arr[2] AS login_day_cnt_3d, IF(retention_cnt_arr[2] IS NULL, 0, register_cnt_arr[2]) AS create_role_day_cnt_3d, retention_cnt_arr[6] AS login_day_cnt_7d, IF(retention_cnt_arr[6] IS NULL, 0, register_cnt_arr[6]) AS create_role_day_cnt_7d, retention_cnt_arr[29] AS login_day_cnt_30d, IF(retention_cnt_arr[29] IS NULL, 0, register_cnt_arr[29]) AS create_role_day_cnt_30d FROM mt_ads_realtime.realtime_basic_create_role_retention a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel}\n",
    "wide_table": "mt_ads_realtime.realtime_basic_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_create_role_retention",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300412",
    "ds_schema": "ba",
    "set_name": "基础版实时-pcu&acu趋势图",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, CASE WHEN point = MAX(point) OVER( PARTITION BY logymd ) AND SUM(online_num) = 0 THEN NULL ELSE SUM(online_num) END AS online_num, MAX(pcu) AS pcu, avg(acu) AS acu FROM ( WITH t AS( SELECT logymd, point, country, region, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_basic_online a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY logymd, point, country, region ), t_pcu AS ( SELECT logymd, point, SUM(online_num) AS online_num, MAX(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS pcu, AVG(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS acu FROM t GROUP BY logymd, point ), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point ) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu, online_num_acu / (point + 1) AS acu FROM ( SELECT *, MAX(pcu) OVER ( PARTITION BY logymd ORDER BY point ) AS max_pcu, SUM(online_num) OVER ( PARTITION BY logymd ORDER BY point ) AS online_num_acu FROM ( SELECT MAX(COALESCE(t_pcu.logymd, t_incr.logymd)) AS logymd, MAX(COALESCE(t_pcu.point, t_incr.point)) AS point, MAX(COALESCE(t_pcu.online_num, NULL)) AS online_num, MAX(COALESCE(t_pcu.pcu, NULL)) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point GROUP BY t_pcu.point ) t ) t ) SELECT logymd, point, online_num, pcu, acu FROM t_all WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) ORDER BY logymd, point ) AS tmp GROUP BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_basic_online",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_online"
    ],
    "dim_tables": [
      "mt_dim.dim_country",
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_online",
      "mt_dim.dim_country",
      "mt_dim.dim_point"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel",
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300413",
    "ds_schema": "ba",
    "set_name": "基础版实时-pcu&acu分区域",
    "set_type": "sql",
    "set_sql": "SELECT region, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM ( SELECT point, region, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_basic_online a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY point, region ) t GROUP BY region\n",
    "wide_table": "mt_ads_realtime.realtime_basic_online",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_online"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_online",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300414",
    "ds_schema": "ba",
    "set_name": "基础版实时-pcu&acu分区域联动",
    "set_type": "sql",
    "set_sql": "SELECT country, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM ( SELECT point, country, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_basic_online a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY point, country ) t GROUP BY country\n",
    "wide_table": "mt_ads_realtime.realtime_basic_online",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_online"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_online",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "IS_USE_CURRENT_POINT",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300415",
    "ds_schema": "ba",
    "set_name": "基础版实时-top3 DAU对应渠道",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT channel, MAX(active_cnt) AS active_cnt FROM ( SELECT channel, point, SUM(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_basic_login a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY point, channel ) t0 GROUP BY channel ), ranked_channels AS( SELECT channel, active_cnt, ROW_NUMBER() OVER( ORDER BY active_cnt DESC ) AS channel_rank FROM base_data ) SELECT channel, active_cnt FROM ranked_channels WHERE channel_rank <= 3\n",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300416",
    "ds_schema": "ba",
    "set_name": "基础版实时-dau渠道下钻总计联动",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, channel, MAX(day_cnt) AS day_cnt FROM mt_ads_realtime.realtime_basic_login a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel ), grouped_data AS( SELECT logymd, CASE WHEN channel IN(#{filter_channel}) THEN channel ELSE '所有其他' END AS channel_group, day_cnt FROM base_data ) SELECT logymd, channel_group AS channel, SUM(day_cnt) AS active_cnt FROM grouped_data GROUP BY logymd, channel_group",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300417",
    "ds_schema": "ba",
    "set_name": "基础版实时-新增玩家数渠道下钻总计联动",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, channel, MAX(day_cnt) AS day_cnt FROM mt_ads_realtime.realtime_basic_create_role a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel ), grouped_data AS( SELECT logymd, CASE WHEN channel IN(#{filter_channel}) THEN channel ELSE '所有其他' END AS channel_group, day_cnt FROM base_data ) SELECT logymd, channel_group AS channel, SUM(day_cnt) AS register_cnt FROM grouped_data GROUP BY logymd, channel_group\n",
    "wide_table": "mt_ads_realtime.realtime_basic_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_create_role",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300418",
    "ds_schema": "ba",
    "set_name": "基础版实时-收入金额渠道下钻总计联动",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, region, country, channel, MAX(day_amt) AS day_amt FROM mt_ads_realtime.realtime_basic_charge a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel ), grouped_data AS( SELECT logymd, CASE WHEN channel IN(#{filter_channel}) THEN channel ELSE '所有其他' END AS channel_group, day_amt FROM base_data ) SELECT logymd, channel_group AS channel, SUM(day_amt) AS day_amt FROM grouped_data GROUP BY logymd, channel_group",
    "wide_table": "mt_ads_realtime.realtime_basic_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300419",
    "ds_schema": "ba",
    "set_name": "基础版实时-arpu渠道下钻总计联动",
    "set_type": "sql",
    "set_sql": "WITH t_dau_view AS( SELECT logymd, country, region, channel, MAX(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_basic_login a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, country, region, channel ), t_charge_view AS( SELECT logymd, country, region, channel, MAX(day_amt) AS pay_amt FROM mt_ads_realtime.realtime_basic_charge a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, country, region, channel ), base_data AS( SELECT COALESCE(dau.logymd, charge.logymd) AS logymd, COALESCE(dau.country, charge.country) AS country, COALESCE(dau.region, charge.region) AS region, COALESCE(dau.channel, charge.channel) AS channel, pay_amt, active_cnt FROM t_charge_view charge FULL JOIN t_dau_view dau ON charge.logymd = dau.logymd AND charge.country = dau.country AND charge.region = dau.region AND charge.channel = dau.channel ), grouped_data AS( SELECT logymd, CASE WHEN channel IN(#{filter_channel}) THEN channel ELSE '所有其他' END AS channel_group, pay_amt, active_cnt FROM base_data ) SELECT logymd, channel_group AS channel, SUM(pay_amt) AS pay_amt, SUM(active_cnt) AS active_cnt FROM grouped_data GROUP BY logymd, channel_group",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_charge",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300420",
    "ds_schema": "ba",
    "set_name": "基础版实时-留存渠道下钻总计联动",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, region, country, channel, MAX(retention_cnt_arr[1]) AS login_day_cnt, MAX(IF(retention_cnt_arr[1] IS NULL, 0, register_cnt_arr[1])) AS create_role_day_cnt, MAX(retention_cnt_arr[2]) AS login_day_cnt_3d, MAX(IF(retention_cnt_arr[2] IS NULL, 0, register_cnt_arr[2])) AS create_role_day_cnt_3d, MAX(retention_cnt_arr[6]) AS login_day_cnt_7d, MAX(IF(retention_cnt_arr[6] IS NULL, 0, register_cnt_arr[6])) AS create_role_day_cnt_7d, MAX(retention_cnt_arr[29]) AS login_day_cnt_30d, MAX(IF(retention_cnt_arr[29] IS NULL, 0, register_cnt_arr[29])) AS create_role_day_cnt_30d FROM mt_ads_realtime.realtime_basic_create_role_retention a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} AND point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) GROUP BY logymd, region, country, channel ), grouped_data AS( SELECT logymd, CASE WHEN channel IN(#{filter_channel}) THEN channel ELSE '所有其他' END AS channel_group, login_day_cnt, create_role_day_cnt, login_day_cnt_3d, create_role_day_cnt_3d, login_day_cnt_7d, create_role_day_cnt_7d, login_day_cnt_30d, create_role_day_cnt_30d FROM base_data ) SELECT logymd, channel_group AS channel, SUM(login_day_cnt) AS login_day_cnt, SUM(create_role_day_cnt) AS create_role_day_cnt, SUM(login_day_cnt_3d) AS login_day_cnt_3d, SUM(create_role_day_cnt_3d) AS create_role_day_cnt_3d, SUM(login_day_cnt_7d) AS login_day_cnt_7d, SUM(create_role_day_cnt_7d) AS create_role_day_cnt_7d, SUM(login_day_cnt_30d) AS login_day_cnt_30d, SUM(create_role_day_cnt_30d) AS create_role_day_cnt_30d FROM grouped_data GROUP BY logymd, channel_group\n",
    "wide_table": "mt_ads_realtime.realtime_basic_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_create_role_retention",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel",
      "IS_USE_CURRENT_POINT"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300421",
    "ds_schema": "ba",
    "set_name": "基础版实时-指标汇总",
    "set_type": "sql",
    "set_sql": "WITH t_dau AS ( SELECT logymd, region, country, channel, MAX(day_cnt) AS active_cnt FROM mt_ads_realtime.realtime_basic_login a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} GROUP BY logymd, region, country, channel ), t_register AS ( SELECT logymd, region, country, channel, MAX(day_cnt) AS register_cnt FROM mt_ads_realtime.realtime_basic_create_role a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} GROUP BY logymd, region, country, channel ), t_charge AS ( SELECT logymd, region, country, channel, MAX(day_amt) AS pay_amt, MAX(day_cnt) AS pay_cnt FROM mt_ads_realtime.realtime_basic_charge a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} GROUP BY logymd, region, country, channel ), t_retention AS ( SELECT logymd, region, country, channel, MAX(retention_cnt_arr[1]) AS login_day_cnt, MAX(IF(retention_cnt_arr[1] IS NULL, 0, register_cnt_arr[1])) AS create_role_day_cnt, MAX(retention_cnt_arr[2]) AS login_day_cnt_3d, MAX(IF(retention_cnt_arr[2] IS NULL, 0, register_cnt_arr[2])) AS create_role_day_cnt_3d, MAX(retention_cnt_arr[6]) AS login_day_cnt_7d, MAX(IF(retention_cnt_arr[6] IS NULL, 0, register_cnt_arr[6])) AS create_role_day_cnt_7d, MAX(retention_cnt_arr[29]) AS login_day_cnt_30d, MAX(IF(retention_cnt_arr[29] IS NULL, 0, register_cnt_arr[29])) AS create_role_day_cnt_30d FROM mt_ads_realtime.realtime_basic_create_role_retention a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} GROUP BY logymd, region, country, channel ), t_online_time AS ( SELECT logymd, region, country, channel, MAX(day_cnt) AS logout_cnt, MAX(online_time) AS online_time FROM mt_ads_realtime.realtime_basic_logout a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} GROUP BY logymd, region, country, channel ) SELECT COALESCE( t_dau.logymd, t_register.logymd, t_charge.logymd, t_retention.logymd, t_online_time.logymd ) AS logymd, COALESCE( t_dau.region, t_register.region, t_charge.region, t_retention.region, t_online_time.region ) AS region, COALESCE( t_dau.country, t_register.country, t_charge.country, t_retention.country, t_online_time.country ) AS country, COALESCE( t_dau.channel, t_register.channel, t_charge.channel, t_retention.channel, t_online_time.channel ) AS channel, active_cnt, register_cnt, pay_amt, pay_cnt, login_day_cnt, create_role_day_cnt, login_day_cnt_3d, create_role_day_cnt_3d, login_day_cnt_7d, create_role_day_cnt_7d, login_day_cnt_30d, create_role_day_cnt_30d, logout_cnt, online_time FROM t_dau FULL JOIN t_register ON t_dau.logymd = t_register.logymd AND t_dau.region = t_register.region AND t_dau.country = t_register.country AND t_dau.channel = t_register.channel FULL JOIN t_charge ON t_dau.logymd = t_charge.logymd AND t_dau.region = t_charge.region AND t_dau.country = t_charge.country AND t_dau.channel = t_charge.channel FULL JOIN t_retention ON t_dau.logymd = t_retention.logymd AND t_dau.region = t_retention.region AND t_dau.country = t_retention.country AND t_dau.channel = t_retention.channel FULL JOIN t_online_time ON t_dau.logymd = t_online_time.logymd AND t_dau.region = t_online_time.region AND t_dau.country = t_online_time.country AND t_dau.channel = t_online_time.channel",
    "wide_table": "mt_ads_realtime.realtime_basic_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_create_role",
      "mt_ads_realtime.realtime_basic_charge",
      "mt_ads_realtime.realtime_basic_create_role_retention",
      "mt_ads_realtime.realtime_basic_logout"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_basic_login",
      "mt_ads_realtime.realtime_basic_create_role",
      "mt_ads_realtime.realtime_basic_charge",
      "mt_ads_realtime.realtime_basic_create_role_retention",
      "mt_ads_realtime.realtime_basic_logout",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300422",
    "ds_schema": "ba",
    "set_name": "基础版离线-top3 dau对应渠道",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, channel, SUM(active_cnt) AS active_cnt FROM mt_ads.ads_gamebi_roger_primary_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${channel} GROUP BY logymd, channel ), ranked_channels AS( SELECT channel, avg(active_cnt) AS active_cnt, ROW_NUMBER() OVER( ORDER BY avg(active_cnt) DESC ) AS channel_rank FROM base_data GROUP BY channel ) SELECT channel, active_cnt FROM ranked_channels WHERE channel_rank <= 3",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "region",
      "country",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300423",
    "ds_schema": "ba",
    "set_name": "基础版离线-新增留存渠道下钻总计联动",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, channel, SUM(register_reten_cnt[1]) AS register_cnt, SUM(IF(register_reten_cnt[2] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_2_total, SUM(IF(register_reten_cnt[3] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_3_total, SUM(IF(register_reten_cnt[7] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_7_total, SUM(IF(register_reten_cnt[14] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_14_total, SUM(IF(register_reten_cnt[30] IS NULL, 0, register_reten_cnt[1])) AS register_reten_cnt_30_total, SUM(register_reten_cnt[2]) AS register_reten_cnt_2, SUM(register_reten_cnt[3]) AS register_reten_cnt_3, SUM(register_reten_cnt[7]) AS register_reten_cnt_7, SUM(register_reten_cnt[14]) AS register_reten_cnt_14, SUM(register_reten_cnt[30]) AS register_reten_cnt_30, SUM(IF(pure_reten_cnt[2] IS NULL, 0, pure_reten_cnt[1])) AS pure_reten_cnt_2_total, SUM(IF(pure_reten_cnt[7] IS NULL, 0, pure_reten_cnt[1])) AS pure_reten_cnt_7_total, SUM(IF(pure_reten_cnt[14] IS NULL, 0, pure_reten_cnt[1])) AS pure_reten_cnt_14_total, SUM(IF(pure_reten_cnt[30] IS NULL, 0, pure_reten_cnt[1])) AS pure_reten_cnt_30_total, SUM(pure_reten_cnt[2]) AS pure_reten_cnt_2, SUM(pure_reten_cnt[7]) AS pure_reten_cnt_7, SUM(pure_reten_cnt[14]) AS pure_reten_cnt_14, SUM(pure_reten_cnt[30]) AS pure_reten_cnt_30 FROM mt_ads.ads_decismart_reten_ltv_df a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE dt = ( SELECT MAX(dt) FROM mt_ads.ads_decismart_reten_ltv_df WHERE ${appname} AND ${date_type} ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} GROUP BY logymd, channel ), grouped_data AS( SELECT logymd, CASE WHEN channel IN(#{filter_channel}) THEN channel ELSE '所有其他' END AS channel_group, register_cnt, register_reten_cnt_2_total, register_reten_cnt_3_total, register_reten_cnt_7_total, register_reten_cnt_14_total, register_reten_cnt_30_total, register_reten_cnt_2, register_reten_cnt_3, register_reten_cnt_7, register_reten_cnt_14, register_reten_cnt_30, pure_reten_cnt_2_total, pure_reten_cnt_7_total, pure_reten_cnt_14_total, pure_reten_cnt_30_total, pure_reten_cnt_2, pure_reten_cnt_7, pure_reten_cnt_14, pure_reten_cnt_30 FROM base_data ) SELECT logymd, channel_group AS channel, SUM(register_reten_cnt_2_total) as register_reten_cnt_2_total, SUM(register_reten_cnt_3_total) as register_reten_cnt_3_total, SUM(register_reten_cnt_7_total) as register_reten_cnt_7_total, SUM(register_reten_cnt_14_total) as register_reten_cnt_14_total, SUM(register_reten_cnt_30_total) as register_reten_cnt_30_total, SUM(register_reten_cnt_2) as register_reten_cnt_2, SUM(register_reten_cnt_3) as register_reten_cnt_3, SUM(register_reten_cnt_7) as register_reten_cnt_7, SUM(register_reten_cnt_14) as register_reten_cnt_14, SUM(register_reten_cnt_30) as register_reten_cnt_30, SUM(pure_reten_cnt_2_total) as pure_reten_cnt_2_total, SUM(pure_reten_cnt_7_total) as pure_reten_cnt_7_total, SUM(pure_reten_cnt_14_total) as pure_reten_cnt_14_total, SUM(pure_reten_cnt_30_total) as pure_reten_cnt_30_total, SUM(pure_reten_cnt_2) as pure_reten_cnt_2, SUM(pure_reten_cnt_7) as pure_reten_cnt_7, SUM(pure_reten_cnt_14) as pure_reten_cnt_14, SUM(pure_reten_cnt_30) as pure_reten_cnt_30 FROM grouped_data GROUP BY logymd, channel_group",
    "wide_table": "mt_ads.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_reten_ltv_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "date_type",
      "logymd",
      "granularity_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "network_group",
      "new_type",
      "install_label",
      "os"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300424",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimaryExternal数据集合",
    "set_type": "sql",
    "set_sql": "SELECT date_range AS date_range ${pushdown_dims}, SUM(pay_cnt) AS pay_cnt, SUM(IF(pay_reten_cnt_2d IS NULL, 0, pay_cnt)) as pay_cnt_2d, SUM(IF(pay_reten_cnt_7d IS NULL, 0, pay_cnt)) as pay_cnt_7d, SUM(pay_reten_cnt_2d) AS pay_reten_cnt_2d, SUM(pay_reten_cnt_7d) AS pay_reten_cnt_7d FROM mt_ads.ads_gamebi_roger_primary_di_external a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} AND user_type = 2 GROUP BY date_range ${pushdown_dims}\n",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di_external",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di_external"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di_external",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "new_type",
      "install_label",
      "os",
      "channel"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300425",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-上新资源解锁情况",
    "set_type": "sql",
    "set_sql": "SELECT logymd, item_id, pay_grade, MAX(item_name) AS item_name, MAX(distribution_type) AS distribution_type, SUM(unlock_item_cnt) AS unlock_item_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, pay_grade, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, use_item_cnt, use_user_cnt, equip_hero_cnt, equip_start_battle_cnt, active_cnt, item_name, item_quality, b.funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_info_di a LEFT OUTER JOIN ( SELECT item_id, item_type, item_name, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id AND a.item_type = b.item_type WHERE a.is_release_item = 1 AND b.is_release_item = 1 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} GROUP BY logymd, item_id, pay_grade",
    "wide_table": "mt_ads.ads_decismart_item_info_di",
    "fact_tables": [
      "mt_ads.ads_decismart_item_info_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_item_info_di",
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur",
      "item_quality",
      "item_id"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "register_dur"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_id"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "amt_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "amt_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300426",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-topN解锁数量对应上新资源",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT item_id, SUM(unlock_item_cnt) AS unlock_item_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, pay_grade, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, use_item_cnt, use_user_cnt, equip_hero_cnt, equip_start_battle_cnt, active_cnt, item_name, item_quality, b.funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_info_di a LEFT OUTER JOIN ( SELECT item_id, item_type, item_name, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id and a.item_type = b.item_type WHERE a.is_release_item = 1 AND b.is_release_item = 1 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} GROUP BY item_id ), t_rank AS( SELECT item_id, SUM(unlock_item_cnt) AS unlock_item_cnt, ROW_NUMBER() OVER( ORDER BY SUM(unlock_item_cnt) DESC ) AS rank_number FROM base_data GROUP BY item_id ) SELECT item_id, unlock_item_cnt, rank_number FROM t_rank WHERE ${rank_number}",
    "wide_table": "mt_ads.ads_decismart_item_info_di",
    "fact_tables": [
      "mt_ads.ads_decismart_item_info_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_item_info_di",
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur",
      "item_quality",
      "item_id",
      "rank_number"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "register_dur"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_id"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "amt_type"
      }
    ],
    "unmatched_placeholders": [
      "rank_number"
    ],
    "unused_variables": [
      "amt_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300427",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-上新资源解锁情况-总计联动",
    "set_type": "sql",
    "set_sql": "SELECT item_id, pay_grade, MAX(item_name) AS item_name, SUM(unlock_item_cnt) AS unlock_item_cnt, SUM(SUM(unlock_item_cnt)) over(PARTITION BY item_id) as unlock_item_cnt_item_total FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, pay_grade, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, use_item_cnt, use_user_cnt, equip_hero_cnt, equip_start_battle_cnt, active_cnt, item_name, item_quality, b.funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_info_di a LEFT OUTER JOIN ( SELECT item_id, item_type, item_name, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id AND a.item_type = b.item_type WHERE a.is_release_item = 1 AND b.is_release_item = 1 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND item_id IN (#{filter_item_id}) GROUP BY item_id, pay_grade",
    "wide_table": "mt_ads.ads_decismart_item_info_di",
    "fact_tables": [
      "mt_ads.ads_decismart_item_info_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_item_info_di",
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur",
      "item_quality"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "register_dur"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "amt_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "amt_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300428",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-全部资源转化情况",
    "set_type": "sql",
    "set_sql": "WITH t_active_cnt AS ( SELECT logymd, SUM(active_cnt) AS active_cnt FROM ( SELECT logymd, appname, granularity_type, date_type, date_range, grouping_name, country, pay_grade, active_cnt FROM mt_ads.ads_decismart_primary_cube_di ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${pay_grade} AND ${grouping_name} GROUP BY logymd ), t_filter_itme_info AS ( SELECT item_id, item_name, item_type, avg(unlock_user_cnt) AS unlock_user_cnt FROM ( SELECT logymd, item_id, item_name, item_type, SUM(unlock_user_cnt) AS unlock_user_cnt FROM ( SELECT a.logymd, a.item_id, b.item_name, b.item_type, unlock_user_cnt FROM mt_ads.ads_decismart_item_info_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_type_name, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id AND a.item_type = b.item_type WHERE a.is_personalization_item = 1 AND b.is_personalization_item = 1 AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} ) a GROUP BY logymd, item_id, item_name, item_type ) a GROUP BY item_id, item_name, item_type HAVING avg(unlock_user_cnt) > 100 ), t_item_info AS ( SELECT logymd, item_id, item_name, item_type, MAX(item_type_name) AS item_type_name, MAX(item_quality) AS item_quality, MAX(distribution_channel) AS distribution_channel, MAX(funnel_type) AS funnel_type, SUM(unlock_item_cnt) AS unlock_item_cnt, SUM(unlock_user_cnt) AS unlock_user_cnt, SUM(equip_user_cnt) AS equip_user_cnt, SUM(equip_start_battle_cnt) AS equip_start_battle_cnt, SUM(equip_hero_cnt) AS equip_hero_cnt, SUM(use_user_cnt) AS use_user_cnt, SUM(use_item_cnt) AS use_item_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, pay_grade, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, use_item_cnt, use_user_cnt, equip_hero_cnt, equip_start_battle_cnt, item_name, b.item_type, item_type_name, item_quality, b.funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_info_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_type_name, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id AND a.item_type = b.item_type WHERE a.is_personalization_item = 1 AND b.is_personalization_item = 1 AND b.item_type <> 3 AND a.item_type <> 3 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} GROUP BY logymd, item_id, item_name, item_type ) SELECT a.logymd, a.item_id, a.item_name, a.item_type, item_type_name, item_quality, distribution_channel, funnel_type, unlock_item_cnt, a.unlock_user_cnt, equip_user_cnt, equip_start_battle_cnt, equip_hero_cnt, use_user_cnt, use_item_cnt, b.active_cnt FROM t_item_info a INNER JOIN t_filter_itme_info c ON a.item_id = c.item_id AND a.item_name = c.item_name AND a.item_type = c.item_type LEFT JOIN t_active_cnt b ON a.logymd = b.logymd\n",
    "wide_table": "mt_ads.ads_decismart_primary_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_primary_cube_di",
      "mt_ads.ads_decismart_item_info_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country",
      "mt_dim.dim_decismart_item_cofing_df"
    ],
    "tables": [
      "mt_ads.ads_decismart_primary_cube_di",
      "mt_ads.ads_decismart_item_info_di",
      "mt_dim.dim_country",
      "mt_dim.dim_decismart_item_cofing_df"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "pay_grade",
      "grouping_name",
      "network_group",
      "register_dur",
      "item_quality",
      "item_id"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "register_dur"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_id"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "amt_type"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [
      "amt_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300429",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-全部资源转化链路",
    "set_type": "sql",
    "set_sql": "WITH t_active_cnt AS ( SELECT logymd, SUM(active_cnt) AS active_cnt FROM ( SELECT logymd, appname, granularity_type, date_type, date_range, grouping_name, country, pay_grade, active_cnt FROM mt_ads.ads_decismart_primary_cube_di ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${pay_grade} AND ${grouping_name} GROUP BY logymd ), t_item_info AS ( SELECT logymd, pay_grade, SUM(unlock_item_cnt) AS unlock_item_cnt, SUM(unlock_user_cnt) AS unlock_user_cnt, SUM(equip_user_cnt) AS equip_user_cnt, SUM(equip_start_battle_cnt) AS equip_start_battle_cnt, SUM(equip_hero_cnt) AS equip_hero_cnt, SUM(use_user_cnt) AS use_user_cnt, SUM(use_item_cnt) AS use_item_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, pay_grade, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, use_item_cnt, use_user_cnt, equip_hero_cnt, equip_start_battle_cnt, item_name, b.item_type, item_type_name, item_quality, b.funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_info_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_type_name, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id AND a.item_type = b.item_type WHERE a.is_personalization_item = 1 AND b.is_personalization_item = 1 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} AND ${item_name} AND ${item_type} GROUP BY logymd, pay_grade ) SELECT a.logymd, pay_grade, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, equip_start_battle_cnt, equip_hero_cnt, use_user_cnt, use_item_cnt, b.active_cnt FROM t_item_info a LEFT JOIN t_active_cnt b ON a.logymd = b.logymd",
    "wide_table": "mt_ads.ads_decismart_primary_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_primary_cube_di",
      "mt_ads.ads_decismart_item_info_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country",
      "mt_dim.dim_decismart_item_cofing_df"
    ],
    "tables": [
      "mt_ads.ads_decismart_primary_cube_di",
      "mt_ads.ads_decismart_item_info_di",
      "mt_dim.dim_country",
      "mt_dim.dim_decismart_item_cofing_df"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "pay_grade",
      "grouping_name",
      "network_group",
      "register_dur",
      "item_quality",
      "item_id",
      "item_name",
      "item_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "register_dur"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_id"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_name"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "amt_type"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [
      "amt_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300430",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-互动特效",
    "set_type": "sql",
    "set_sql": "WITH t_filter_item AS ( SELECT item_id, avg(use_user_cnt) AS use_user_cnt FROM ( SELECT logymd, item_id, SUM(use_user_cnt) AS use_user_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, scene_type, use_item_cnt, use_user_cnt, friends_use_item_cnt, nonfriends_use_item_cnt, grouping_name, item_name, item_quality, funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_interactive_effects_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id WHERE b.is_personalization_item = 1 AND b.item_type = 6 ) a WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND grouping_name = '(all)' GROUP BY logymd, item_id ) a GROUP BY item_id HAVING avg(use_user_cnt) > 100 ), t_item_info AS ( SELECT logymd, item_id, MAX(item_name) AS item_name, SUM(use_item_cnt) AS use_item_cnt, SUM(use_user_cnt) AS use_user_cnt, SUM(friends_use_item_cnt) AS friends_use_item_cnt, SUM(nonfriends_use_item_cnt) AS nonfriends_use_item_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, scene_type, use_item_cnt, use_user_cnt, friends_use_item_cnt, nonfriends_use_item_cnt, grouping_name, item_name, item_quality, funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_interactive_effects_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id WHERE b.is_personalization_item = 1 AND b.item_type = 6 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} AND grouping_name = '(all)' GROUP BY logymd, item_id ) SELECT logymd, a.item_id, item_name, use_item_cnt, a.use_user_cnt, friends_use_item_cnt, nonfriends_use_item_cnt FROM t_item_info a INNER JOIN t_filter_item b ON a.item_id = b.item_id\n",
    "wide_table": "mt_ads.ads_decismart_item_interactive_effects_di",
    "fact_tables": [
      "mt_ads.ads_decismart_item_interactive_effects_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_item_interactive_effects_di",
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur",
      "item_quality",
      "item_id"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "register_dur"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_id"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "amt_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "amt_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300431",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-互动特效物品使用场景",
    "set_type": "sql",
    "set_sql": "SELECT logymd, item_id, scene_type, MAX(item_name) AS item_name, SUM(use_item_cnt) AS use_item_cnt, SUM(use_user_cnt) AS use_user_cnt, SUM(friends_use_item_cnt) AS friends_use_item_cnt, SUM(nonfriends_use_item_cnt) AS nonfriends_use_item_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, scene_type, use_item_cnt, use_user_cnt, friends_use_item_cnt, nonfriends_use_item_cnt, grouping_name, item_name, item_quality, funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_interactive_effects_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id WHERE b.is_personalization_item = 1 and b.item_type = 6 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} AND grouping_name = '(scene_type)' GROUP BY logymd, item_id, scene_type",
    "wide_table": "mt_ads.ads_decismart_item_interactive_effects_di",
    "fact_tables": [
      "mt_ads.ads_decismart_item_interactive_effects_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_item_interactive_effects_di",
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group",
      "pay_grade",
      "register_dur",
      "item_quality",
      "item_id"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "region"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "network_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "pay_grade"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "register_dur"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "item_id"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "amt_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "amt_type"
    ],
    "used_by_metrics": 0
  }
]