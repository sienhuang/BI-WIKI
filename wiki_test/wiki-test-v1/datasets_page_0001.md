[
  {
    "dataset_id": "0",
    "ds_schema": "ba",
    "set_name": "指标数据集",
    "set_type": "dynamic",
    "set_sql": "select 1",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "200000",
    "ds_schema": "ba",
    "set_name": "实时数据集",
    "set_type": "sql",
    "set_sql": "select logymd, ((hour(time)*3600 + minute(time)*60 + second(time)) div 300) point, count(distinct roleid) num from MOBA.GameServer_create_role where zoneid div 1000 < 57 and ${logymd} and ${curdiamond} group by point, logymd order by point ",
    "wide_table": "MOBA.GameServer_create_role",
    "fact_tables": [
      "MOBA.GameServer_create_role"
    ],
    "dim_tables": [],
    "tables": [
      "MOBA.GameServer_create_role"
    ],
    "placeholders": [
      "logymd",
      "curdiamond"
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
        "variableName": "curdiamond"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300005",
    "ds_schema": "ba",
    "set_name": "离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": " SELECT date_range AS logymd, SUM(register_cnt) AS register_cnt, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt, SUM(recurring_cnt_30days) AS recurring_cnt_30days, SUM(pay_cnt) AS pay_cnt, SUM(online_dur) AS online_dur, SUM(register_cnt_total) AS register_cnt_total FROM mt_ads.ads_gamebi_roger_primary_di a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} AND ${sub_channel} GROUP BY date_range",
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
    "dataset_id": "300006",
    "ds_schema": "ba",
    "set_name": "国家配置信息",
    "set_type": "table",
    "set_sql": "(select  country_code,country_name from mt_dim.dim_country_nova where definition_type = 0 UNION select  country_code,country_name  from mt_dim.dim_country) AS t",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_country_nova",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_dim.dim_country_nova",
      "mt_dim.dim_country"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300007",
    "ds_schema": "ba",
    "set_name": "分区域活跃，回流",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, sum(active_cnt) as active_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days from test.ads_gamebi_roger_pcuacu_di a  left outer join ( select region, country_type ,definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} group by date_range, region",
    "wide_table": "test.ads_gamebi_roger_pcuacu_di",
    "fact_tables": [
      "test.ads_gamebi_roger_pcuacu_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_roger_pcuacu_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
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
    "dataset_id": "300008",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, pcu, acu from mt_ads.ads_gamebi_roger_primary_cube_di  where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${definition_type} and ${grouping_name} and ${channel}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di"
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
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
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
        "valueBind": "qf_ignore",
        "variableName": "sub_channel"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [
      "user_type",
      "os",
      "sub_channel"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300009",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": "SELECT logymd, b.region AS region, a.country AS country, SUM(register_cnt) AS register_cnt, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt, SUM(recurring_cnt_30days) AS recurring_cnt_30days FROM mt_ads.ads_gamebi_roger_primary_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel} GROUP BY logymd, region, country",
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
    "dataset_id": "300010",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": "select region, sum(pcu) as pcu, sum(acu) as acu from test.ads_gamebi_roger_pcuacu_di  a  left outer join ( select region, country_type ,definition_type , country_code from test.dim_country_new where ${definition_type} ) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} group by region",
    "wide_table": "test.ads_gamebi_roger_pcuacu_di",
    "fact_tables": [
      "test.ads_gamebi_roger_pcuacu_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_roger_pcuacu_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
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
    "dataset_id": "300011",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": "select country, sum(pcu) as pcu, sum(acu) as acu from test.ads_gamebi_roger_pcuacu_di  a  left outer join ( select region, country_type ,definition_type , country_code from test.dim_country_new where ${definition_type} ) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} group by country",
    "wide_table": "test.ads_gamebi_roger_pcuacu_di",
    "fact_tables": [
      "test.ads_gamebi_roger_pcuacu_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_roger_pcuacu_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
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
    "dataset_id": "300012",
    "ds_schema": "ba",
    "set_name": "离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "SELECT date_range AS logymd, country, b.region AS region, network, register_cnt , pure_register_cnt, active_cnt, active_cnt_30days, pay_cnt, pay_amt , active_pay_30d_cnt, active_register_pay_30d_cnt, active_register_30d_cnt, recurring_cnt_30days, nologin_cnt_30days , register_reten_cnt[1] AS register_day1, register_reten_cnt[2] AS register_day2, register_reten_cnt[3] AS register_day3, register_reten_cnt[3] AS register_day3, register_reten_cnt[4] AS register_day7 , register_reten_cnt[5] AS register_day14, register_reten_cnt[6] AS register_day30, recurring_reten_cnt[1] AS recurring_day1, recurring_reten_cnt[2] AS recurring_day2, recurring_reten_cnt[3] AS recurring_day3 , recurring_reten_cnt[4] AS recurring_day7, recurring_reten_cnt[5] AS recurring_day14, recurring_reten_cnt[6] AS recurring_day30, pure_reten_cnt[1] AS pure_reten_day1, pure_reten_cnt[2] AS pure_reten_day2 , pure_reten_cnt[4] AS pure_reten_day7, pure_reten_cnt[6] AS pure_reten_day30, old_reten_cnt[1] AS old_reten_day1, old_reten_cnt[2] AS old_reten_day2, old_reten_cnt[4] AS old_reten_day7 , old_reten_cnt[6] AS old_reten_day30, NULL AS pcu, NULL AS acu FROM mt_ads.ads_gamebi_roger_primary_di a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} UNION ALL SELECT date_range AS logymd, country, region, network, NULL , NULL, NULL, NULL, NULL, NULL , NULL, NULL, NULL, NULL, NULL , NULL, NULL, NULL, NULL, NULL , NULL, NULL, NULL, NULL, NULL , NULL, NULL, NULL, NULL, NULL , NULL, NULL, NULL, NULL, NULL , NULL, pcu, acu FROM mt_ads.ads_gamebi_roger_primary_cube_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_ads.ads_gamebi_roger_primary_cube_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_ads.ads_gamebi_roger_primary_cube_di",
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
      }
    ],
    "unmatched_placeholders": [
      "region",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300013",
    "ds_schema": "ba",
    "set_name": "指标配置",
    "set_type": "table",
    "set_sql": "test.metrics",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300014",
    "ds_schema": "ba",
    "set_name": "事件信息配置",
    "set_type": "table",
    "set_sql": "(select `id`,`date`, `event_type` ,`subdivision_type`, `country`, `event_name` from `mt_dim`.`dim_calendar_event_df` where dt = (select max(dt) from `mt_dim`.`dim_calendar_event_df`)) as t",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300015",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域活跃回流数据",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by logymd, region",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300016",
    "ds_schema": "ba",
    "set_name": "经分二级指标非cube数据",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, country, region, indicator_map from mt_ads_pre.ads_gamebi_roger_secondary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} and ${sub_channel}",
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
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300017",
    "ds_schema": "ba",
    "set_name": "经分二级指标cube数据",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, indicator_map from test.ads_gamebi_roger_secondary_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${definition_type} and ${grouping_name}",
    "wide_table": "test.ads_gamebi_roger_secondary_cube_di",
    "fact_tables": [
      "test.ads_gamebi_roger_secondary_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_roger_secondary_cube_di"
    ],
    "placeholders": [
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
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300018",
    "ds_schema": "ba",
    "set_name": "实时指标卡——活跃",
    "set_type": "sql",
    "set_sql": " SELECT logymd, region, country, network , max(day_cnt) AS day_cnt FROM mt_ads_realtime.realtime_login a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) GROUP BY logymd, region, country, network",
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
    "dataset_id": "300019",
    "ds_schema": "ba",
    "set_name": "实时指标卡——收入",
    "set_type": "sql",
    "set_sql": "with global_max AS ( SELECT MAX(point) AS max_point FROM mt_ads_realtime.realtime_charge WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND country <> 'us_compliance' ) SELECT country, region, MAX(day_amt) AS day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code CROSS JOIN global_max g WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND point <= g.max_point AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region\n",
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
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "IS_USE_CURRENT_POINT",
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
    "dataset_id": "300020",
    "ds_schema": "ba",
    "set_name": "实时指标卡——新增",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from (select granularity_type,date_type,appname,logymd,point, country,network,point_cnt,day_cnt  from mt_ads_realtime.realtime_create_role_test)  a  left outer join ( select region, country_type ,definition_type , country_code from  mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country} and ${region} group by  country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_test",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300021",
    "ds_schema": "ba",
    "set_name": "实时指标卡——pcu/acu(不筛选国家)",
    "set_type": "sql",
    "set_sql": "select point, sum(online_num) as pcu,sum(online_num) as acu from (select granularity_type,date_type,appname,logymd,point,country,dim_type,online_num from mlbb.realtime_online_test) a where online_num != 0 and dim_type = 'all' and ${logymd} and ${appname} and ${granularity_type} and ${date_type} group by point",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type"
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
    "unused_variables": [
      "country",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300022",
    "ds_schema": "ba",
    "set_name": "实时指标卡——pcu/acu(筛选国家)",
    "set_type": "sql",
    "set_sql": "select point, sum(online_num) as pcu,sum(online_num) as acu from (select granularity_type,date_type,appname,logymd,point,country,dim_type,online_num from mlbb.realtime_online_test)  a  left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where ${definition_type} ) b on a.country = b.country_code where online_num != 0 and dim_type = 'country' and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country} and ${region} group by point",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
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
    "dataset_id": "300023",
    "ds_schema": "ba",
    "set_name": "实时指标卡——回流",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt \nfrom (select granularity_type,date_type,appname,logymd,point,country,network,point_cnt,day_cnt from mt_ads_realtime.realtime_recurring_test)  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code \nwhere point <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country}  and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_recurring_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_recurring_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_recurring_test",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300024",
    "ds_schema": "ba",
    "set_name": "实时趋势图——活跃",
    "set_type": "sql",
    "set_sql": "select logymd,point, country, region, sum(point_cnt) as point_cnt, sum(day_cnt) as day_cnt from (select granularity_type,date_type,appname,logymd,point,country,network,point_cnt,day_cnt from mt_ads_realtime.realtime_login)  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd,point, country, region",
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
    "dataset_id": "300025",
    "ds_schema": "ba",
    "set_name": "实时指标汇总（筛选国家）",
    "set_type": "sql",
    "set_sql": "select m.country,m.region,active_cnt,create_role_cnt,recurring_cnt,charge_amt,pcu,acu from(select country,region,sum(active_cnt) AS active_cnt, sum(create_role_cnt) AS create_role_cnt, sum(recurring_cnt) AS recurring_cnt, sum(charge_amt) AS charge_amt from(select granularity_type,date_type,appname,logymd,point,country,network,day_cnt as active_cnt,0 as create_role_cnt,0 as recurring_cnt,0 as charge_amt,0 as pcu,0 as acu  from mlbb.realtime_login_test where point = (SELECT MAX(point) FROM mlbb.realtime_login_test WHERE ${logymd}) union all select granularity_type,date_type,appname,logymd,point,country,network,0 as active_cnt,day_cnt as create_role_cnt,0 as recurring_cnt,0 as charge_amt,0 as pcu,0 as acu  from mlbb.realtime_create_role_test  where point = (SELECT MAX(point) FROM mlbb.realtime_create_role_test WHERE ${logymd}) union all select granularity_type,date_type,appname,logymd,point, country, network,0 as active_cnt,0 as create_role_cnt,day_cnt as recurring_cnt,0 as charge_amt,0 as pcu,0 as acu from mlbb.realtime_recurring_test where point = (SELECT MAX(point) FROM mlbb.realtime_recurring_test WHERE ${logymd})  union all select granularity_type,date_type,appname,logymd,point, country,network,0 as active_cnt,0 as create_role_cnt,0 as recurring_cnt,day_amt as charge_amt,0 as pcu,0 as acu  from mlbb.realtime_charge_test where point = (SELECT MAX(point) FROM mlbb.realtime_charge_test WHERE ${logymd}))a left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where ${definition_type} ) b on a.country = b.country_code  where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country}  and ${region} group by country, region)m left outer join (select country, region, max(online_num) pcu,avg(online_num) as acu from(select country, region,point,sum(online_num) as online_num from(select granularity_type,date_type,appname,logymd,point, country,network,online_num from mlbb.realtime_online_test where online_num != 0 and dim_type = 'country') a left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where ${definition_type} ) b on a.country = b.country_code  where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country}  and ${region}  group by country, region,point)t1 group by   country, region)n on m.country=n.country and m.region=n.region",
    "wide_table": "mlbb.realtime_login_test",
    "fact_tables": [
      "mlbb.realtime_login_test",
      "mlbb.realtime_create_role_test",
      "mlbb.realtime_recurring_test",
      "mlbb.realtime_charge_test",
      "mlbb.dim_country_new",
      "mlbb.realtime_online_test"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_login_test",
      "mlbb.realtime_create_role_test",
      "mlbb.realtime_recurring_test",
      "mlbb.realtime_charge_test",
      "mlbb.dim_country_new",
      "mlbb.realtime_online_test"
    ],
    "placeholders": [
      "logymd",
      "definition_type",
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
    "dataset_id": "300026",
    "ds_schema": "ba",
    "set_name": "实时指标汇总（不筛选国家）",
    "set_type": "sql",
    "set_sql": "select country,region,active_cnt,create_role_cnt,recurring_cnt,charge_amt,pcu,acu from(select country,region,sum(active_cnt) AS active_cnt, sum(create_role_cnt) AS create_role_cnt, sum(recurring_cnt) AS recurring_cnt, sum(charge_amt) AS charge_amt from(select country,region,active_cnt,create_role_cnt,recurring_cnt,charge_amt from(select granularity_type,date_type,appname,logymd,point,lower(country) as country,network,day_cnt as active_cnt,0 as create_role_cnt,0 as recurring_cnt,0 as charge_amt,0 as pcu,0 as acu  from mlbb.realtime_login_test where point = (SELECT MAX(point) FROM mlbb.realtime_login_test WHERE ${logymd}) union all select granularity_type,date_type,appname,logymd,point,lower(country) as country,network,0 as active_cnt,day_cnt as create_role_cnt,0 as recurring_cnt,0 as charge_amt,0 as pcu,0 as acu  from mlbb.realtime_create_role_test  where point = (SELECT MAX(point) FROM mlbb.realtime_create_role_test WHERE ${logymd}) union all select granularity_type,date_type,appname,logymd,point, lower(country) as country, '' as network,0 as active_cnt,0 as create_role_cnt,day_cnt as recurring_cnt,0 as charge_amt,0 as pcu,0 as acu from mlbb.realtime_recurring_test where point = (SELECT MAX(point) FROM mlbb.realtime_recurring_test WHERE ${logymd})  union all select granularity_type,date_type,appname,logymd,point,lower(country) as country,network,0 as active_cnt,0 as create_role_cnt,0 as recurring_cnt,day_amt as charge_amt,0 as pcu,0 as acu  from mlbb.realtime_charge_test where point = (SELECT MAX(point) FROM mlbb.realtime_charge_test WHERE ${logymd}) )a left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where definition_type='0' ) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type})t1 group by country,region)m cross join (select max(pcu) pcu ,avg(acu) acu from (select point, sum(online_num) as pcu,sum(online_num) as acu from mlbb.realtime_online_test where online_num != 0 and dim_type = 'all' and ${logymd} and ${appname} and ${granularity_type} and ${date_type} group by point)t2)t",
    "wide_table": "mlbb.realtime_login_test",
    "fact_tables": [
      "mlbb.realtime_login_test",
      "mlbb.realtime_create_role_test",
      "mlbb.realtime_recurring_test",
      "mlbb.realtime_charge_test",
      "mlbb.dim_country_new",
      "mlbb.realtime_online_test"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_login_test",
      "mlbb.realtime_create_role_test",
      "mlbb.realtime_recurring_test",
      "mlbb.realtime_charge_test",
      "mlbb.dim_country_new",
      "mlbb.realtime_online_test"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type"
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
    "unused_variables": [
      "country",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300027",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——活跃",
    "set_type": "sql",
    "set_sql": "SELECT country, region, MAX(day_cnt) AS day_cnt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt FROM mt_ads_realtime.realtime_login ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @ @system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region\n",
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
    "dataset_id": "300028",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——收入",
    "set_type": "sql",
    "set_sql": "with global_max AS ( SELECT MAX(point) AS max_point FROM mt_ads_realtime.realtime_charge WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND country <> 'us_compliance' ) SELECT country, region, MAX(day_amt) AS day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code CROSS JOIN global_max g WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND point <= g.max_point AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region",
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
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "IS_USE_CURRENT_POINT",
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
    "dataset_id": "300029",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——新增",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from (select granularity_type,date_type,appname,logymd,point,country,network,point_cnt,day_cnt  from mt_ads_realtime.realtime_create_role_test)  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country}  and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_test",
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
    "dataset_id": "300030",
    "ds_schema": "ba",
    "set_name": "1-实时分区域数据——pcu/acu(不筛选国家)",
    "set_type": "sql",
    "set_sql": "select point, sum(online_num) as pcu,sum(online_num) as acu from (select granularity_type,date_type,appname,logymd,point, country,dim_type,online_num from mlbb.realtime_online_test) a where online_num != 0 and dim_type = 'all' and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  group by point",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type"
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
    "unused_variables": [
      "country",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300031",
    "ds_schema": "ba",
    "set_name": "2-实时分区域数据——pcu/acu(不筛选国家)",
    "set_type": "sql",
    "set_sql": "select country, region, max(online_num) pcu,avg(online_num) as acu from(select country, region,point,sum(online_num) as online_num from(select granularity_type,date_type,appname,logymd,point,country,network,online_num from mlbb.realtime_online_test where online_num != 0 and dim_type = 'country') a left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where ${definition_type} ) b on a.country = b.country_code  where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country}  and ${region}  group by country, region,point)t1 group by   country, region",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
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
    "dataset_id": "300032",
    "ds_schema": "ba",
    "set_name": "1-实时分区域数据——pcu/acu(筛选国家)",
    "set_type": "sql",
    "set_sql": "select point, sum(online_num) as pcu,sum(online_num) as acu from (select granularity_type,date_type,appname,logymd,point, country,dim_type,online_num from mlbb.realtime_online_test)  a  left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where ${definition_type} ) b on a.country = b.country_code where online_num != 0 and dim_type = 'country' and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country} and ${region} group by point",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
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
    "dataset_id": "300033",
    "ds_schema": "ba",
    "set_name": "2-实时分区域数据——pcu/acu(筛选国家)",
    "set_type": "sql",
    "set_sql": "select country, region, max(online_num) pcu,avg(online_num) as acu from(select country, region,point,sum(online_num) as online_num from(select granularity_type,date_type,appname,logymd,point,country, network,online_num from mlbb.realtime_online_test where online_num != 0 and dim_type = 'country') a left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where ${definition_type} ) b on a.country = b.country_code  where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country}  and ${region}  group by country, region,point)t1 group by   country, region",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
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
    "dataset_id": "300034",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——回流",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from (select granularity_type,date_type,appname,logymd,point,country,network,point_cnt,day_cnt from mt_ads_realtime.realtime_recurring)  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country} and ${region} group by country, region",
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
    "dataset_id": "300035",
    "ds_schema": "ba",
    "set_name": "实时趋势图——收入",
    "set_type": "sql",
    "set_sql": "with global_max AS ( SELECT MAX(point) AS max_point FROM mt_ads_realtime.realtime_charge WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND country <> 'us_compliance' ) SELECT logymd, point, country, region, SUM(point_amt) AS point_amt, SUM(day_amt) AS day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code CROSS JOIN global_max g WHERE ${logymd} AND point <= g.max_point AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY logymd, point, country, region\n",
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
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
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
    "dataset_id": "300036",
    "ds_schema": "ba",
    "set_name": "实时趋势图——新增",
    "set_type": "sql",
    "set_sql": "select logymd,point, country, region, sum(point_cnt) as point_cnt, sum(day_cnt) as day_cnt from (select granularity_type,date_type,appname,logymd,point,country,network,point_cnt,day_cnt  from mt_ads_realtime.realtime_create_role_test)  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country} and ${region} group by logymd,point, country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_test",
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
    "dataset_id": "300037",
    "ds_schema": "ba",
    "set_name": "实时趋势图——回流",
    "set_type": "sql",
    "set_sql": "select logymd,point, country, region, sum(point_cnt) as point_cnt, sum(day_cnt) as day_cnt from (select granularity_type,date_type,appname,logymd,point,country,network,point_cnt,day_cnt from mt_ads_realtime.realtime_recurring)  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  ${logymd} and ${appname} and ${granularity_type} and ${date_type}  and ${country}  and ${region} group by logymd,point, country, region",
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
    "dataset_id": "300038",
    "ds_schema": "ba",
    "set_name": "实时趋势图——pcu/acu(不筛选国家)",
    "set_type": "sql",
    "set_sql": "select logymd,point, sum(online_num) as pcu,sum(online_num) as acu from (select granularity_type,date_type,appname,logymd,point, country,dim_type,online_num from mlbb.realtime_online_test) a where online_num != 0 and dim_type = 'all' and ${logymd} and ${appname} and ${granularity_type} and ${date_type}  group by logymd,point",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type"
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
    "unused_variables": [
      "country",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300039",
    "ds_schema": "ba",
    "set_name": "实时趋势图——pcu/acu(筛选国家)",
    "set_type": "sql",
    "set_sql": "select logymd,point,country, region, max(online_num) pcu,avg(online_num) as acu from(select logymd,country, region,point,sum(online_num) as online_num from(select granularity_type,date_type,appname,logymd,point, country,network,online_num from mlbb.realtime_online_test where online_num != 0 and dim_type = 'country') a left outer join ( select region, country_type ,definition_type , country_code from mlbb.dim_country_new where ${definition_type} ) b on a.country = b.country_code  where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country}  and ${region}  group by logymd,country, region,point)t1 group by   logymd,point,country, region",
    "wide_table": "mlbb.realtime_online_test",
    "fact_tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_online_test",
      "mlbb.dim_country_new"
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
    "dataset_id": "300040",
    "ds_schema": "ba",
    "set_name": "实时指标卡——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT MAX(online_num) AS online_num, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_test WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name}\n",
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
    "dataset_id": "300041",
    "ds_schema": "ba",
    "set_name": "实时趋势图——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, CASE WHEN point = MAX(point) OVER( PARTITION BY logymd ) AND SUM(online_num) = 0 THEN NULL ELSE SUM(online_num) END AS online_num, MAX(pcu) AS pcu, avg(acu) AS acu FROM ( WITH t AS( SELECT logymd, point, country, region, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point ), t_pcu AS ( SELECT logymd, point, SUM(online_num) AS online_num, MAX(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS pcu, AVG(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS acu FROM t GROUP BY logymd, point ), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point ) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu, online_num_acu / (point + 1) AS acu FROM ( SELECT *, MAX(pcu) OVER ( PARTITION BY logymd ORDER BY point ) AS max_pcu, SUM(online_num) OVER ( PARTITION BY logymd ORDER BY point ) AS online_num_acu FROM ( SELECT max(COALESCE(t_pcu.logymd, t_incr.logymd)) AS logymd, max(COALESCE(t_pcu.point, t_incr.point)) AS point, max(COALESCE(t_pcu.online_num, NULL)) AS online_num, max(COALESCE(t_pcu.pcu, NULL)) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point group by t_pcu.point ) t ) t ) SELECT logymd, point, online_num, pcu, acu FROM t_all WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) ORDER BY logymd, point ) AS tmp GROUP BY logymd, point",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300042",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT region, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_test WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY region",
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
    "dataset_id": "300043",
    "ds_schema": "ba",
    "set_name": "实时指标汇总",
    "set_type": "sql",
    "set_sql": "SELECT CASE WHEN t1.region IS NOT NULL THEN t1.region WHEN t2.region IS NOT NULL THEN t2.region END AS region, CASE WHEN t1.country IS NOT NULL THEN t1.country WHEN t2.country IS NOT NULL THEN t2.country END AS country, t1.active_cnt, t1.create_role_cnt, t1.recurring_cnt, t1.charge_amt, t2.pcu, t2.acu FROM ( SELECT country, region, MAX(active_cnt) AS active_cnt, MAX(create_role_cnt) AS create_role_cnt, MAX(recurring_cnt) AS recurring_cnt, MAX(charge_amt) AS charge_amt, NULL AS pcu, NULL AS acu FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, day_cnt AS active_cnt, NULL AS create_role_cnt, NULL AS recurring_cnt, NULL AS charge_amt, NULL AS pcu, NULL AS acu FROM mt_ads_realtime.realtime_login UNION ALL SELECT granularity_type, date_type, appname, logymd, point, country, network, NULL AS active_cnt, day_cnt AS create_role_cnt, NULL AS recurring_cnt, NULL AS charge_amt, NULL AS pcu, NULL AS acu FROM mt_ads_realtime.realtime_create_role UNION ALL SELECT granularity_type, date_type, appname, logymd, point, country, network, NULL AS active_cnt, NULL AS create_role_cnt, day_cnt AS recurring_cnt, NULL AS charge_amt, NULL AS pcu, NULL AS acu FROM mt_ads_realtime.realtime_recurring UNION ALL SELECT granularity_type, date_type, appname, logymd, point, country, network, NULL AS active_cnt, NULL AS create_role_cnt, NULL AS recurring_cnt, day_amt AS charge_amt, NULL AS pcu, NULL AS acu FROM mt_ads_realtime.realtime_charge CROSS JOIN ( SELECT MAX(point) AS max_point FROM mt_ads_realtime.realtime_charge WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND country <> 'us_compliance' ) g WHERE point <= g.max_point ) a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region ) t1 FULL JOIN ( SELECT country, region, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country, region ) t2 ON t1.country = t2.country AND t1.region = t2.region\n",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_online_cube_view"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_online_cube_view",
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
    "dataset_id": "300044",
    "ds_schema": "ba",
    "set_name": "实时分国家数据——活跃",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_cnt) as day_cnt from  mlbb.realtime_login_test a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  point <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mlbb.realtime_login_test",
    "fact_tables": [
      "mlbb.realtime_login_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mlbb.realtime_login_test",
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
    "dataset_id": "300045",
    "ds_schema": "ba",
    "set_name": "实时分国家数据——收入",
    "set_type": "sql",
    "set_sql": "with global_max AS ( SELECT MAX(point) AS max_point FROM mt_ads_realtime.realtime_charge WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND country <> 'us_compliance' ) SELECT logymd ${pushdown_dims}, MAX(day_amt) AS day_amt FROM mt_ads_realtime.realtime_charge a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code CROSS JOIN global_max g WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND point <= g.max_point AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY logymd ${pushdown_dims}",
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
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "pushdown_dims",
      "definition_type",
      "IS_USE_CURRENT_POINT",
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
    "dataset_id": "300046",
    "ds_schema": "ba",
    "set_name": "实时分国家数据—新增",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_cnt) as day_cnt from mt_ads_realtime.realtime_create_role_test  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  point  <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_create_role_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_test",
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
    "dataset_id": "300047",
    "ds_schema": "ba",
    "set_name": "实时分国家数据—pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT country, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_us_test WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country",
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
    "dataset_id": "300048",
    "ds_schema": "ba",
    "set_name": "实时分国家数据—回流",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_cnt) as day_cnt from mt_ads_realtime.realtime_recurring  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  point <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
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
    "dataset_id": "300049",
    "ds_schema": "ba",
    "set_name": "国家下拉框配置",
    "set_type": "sql",
    "set_sql": "select * from test.dim_gamebi_country where  ${appname} and ${region} and ${country_code} and ${definition_type}",
    "wide_table": "test.dim_gamebi_country",
    "fact_tables": [
      "test.dim_gamebi_country"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_country"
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
    "dataset_id": "300050",
    "ds_schema": "ba",
    "set_name": "竞技中心趋势图",
    "set_type": "sql",
    "set_sql": "select case when ds0.logymd is not null then ds0.logymd when ds1.logymd is not null then ds1.logymd end as logymd, ds0.compet_appname, compet_act_cnt, compet_day_login_duration, compet_reten_cnt_2days, compet_reten_cnt_7days, compet_reten_cnt_30days, mlbb_act_cnt, mlbb_day_login_duration, mlbb_reten_cnt_2days, mlbb_reten_cnt_7days, mlbb_reten_cnt_30days from( select logymd, compet_appname, sum(compet_act_cnt) as compet_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(reten_cnt_2days) as compet_reten_cnt_2days, sum(reten_cnt_7days) as compet_reten_cnt_7days, sum(reten_cnt_30days) as compet_reten_cnt_30days from test.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${compet_appname} and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, compet_appname) ds0 full join ( select logymd, sum(compet_act_cnt) as mlbb_act_cnt, sum(compet_day_login_duration) as mlbb_day_login_duration, sum(reten_cnt_2days) as mlbb_reten_cnt_2days, sum(reten_cnt_7days) as mlbb_reten_cnt_7days, sum(reten_cnt_30days) as mlbb_reten_cnt_30days from test.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and compet_appname = '大盘' and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd) ds1 on ds0.logymd = ds1.logymd",
    "wide_table": "test.ads_mlbb_competitor_account_di",
    "fact_tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "compet_appname",
      "player_type",
      "country",
      "region",
      "battle_level_range",
      "day_last_bigranklvl"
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
        "variableName": "player_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_level_range"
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
        "variableName": "day_last_bigranklvl"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      }
    ],
    "unmatched_placeholders": [
      "compet_appname"
    ],
    "unused_variables": [
      "appname"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300051",
    "ds_schema": "ba",
    "set_name": "竞技中心指标汇总",
    "set_type": "sql",
    "set_sql": "select ${DYNAMIC_GROUPBY_DIMS}, sum(compet_act_cnt) as compet_act_cnt, sum(mlbb_act_cnt) as mlbb_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(compet_reten_cnt_2days) as compet_reten_cnt_2days, sum(compet_reten_cnt_7days) as compet_reten_cnt_7days, sum(compet_reten_cnt_30days) as compet_reten_cnt_30days from( select compet.logymd as logymd, compet.region as region, compet.country as country, compet.compet_appname, config.app_order, compet_act_cnt, compet_day_login_duration, compet_reten_cnt_2days, compet_reten_cnt_7days, compet_reten_cnt_30days, mlbb_act_cnt from ( select logymd, region, country, compet_appname, sum(compet_act_cnt) as compet_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(reten_cnt_2days) as compet_reten_cnt_2days, sum(reten_cnt_7days) as compet_reten_cnt_7days, sum(reten_cnt_30days) as compet_reten_cnt_30days from test.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${compet_appname} and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, region, country, compet_appname) compet left join ( select logymd, region, country, sum(compet_act_cnt) as mlbb_act_cnt from test.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and compet_appname = '大盘' and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, region, country) mlbb on compet.logymd = mlbb.logymd and compet.region = mlbb.region and compet.country = mlbb.country left join ( SELECT app_name, app_order FROM test.dim_gamebi_competitor_config WHERE logymd = ( SELECT MAX(logymd) FROM test.dim_gamebi_competitor_config)) config on compet.compet_appname = config.app_name) AS T1 group by ${DYNAMIC_GROUPBY_DIMS}",
    "wide_table": "test.ads_mlbb_competitor_account_di",
    "fact_tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_country_new",
      "test.dim_gamebi_competitor_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_country_new",
      "test.dim_gamebi_competitor_config"
    ],
    "placeholders": [
      "DYNAMIC_GROUPBY_DIMS",
      "definition_type",
      "logymd",
      "compet_appname",
      "player_type",
      "country",
      "region",
      "battle_level_range",
      "day_last_bigranklvl"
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
        "variableName": "compet_appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "player_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_level_range"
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
        "variableName": "day_last_bigranklvl"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      }
    ],
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300052",
    "ds_schema": "ba",
    "set_name": "游戏下拉框配置",
    "set_type": "sql",
    "set_sql": "SELECT app_name as appname,app_order FROM test.dim_gamebi_competitor_config WHERE logymd = (SELECT MAX(logymd)  FROM  test.dim_gamebi_competitor_config)  and  app_name = '大盘1' ",
    "wide_table": "test.dim_gamebi_competitor_config",
    "fact_tables": [
      "test.dim_gamebi_competitor_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_competitor_config"
    ],
    "placeholders": [],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "appname"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300053",
    "ds_schema": "ba",
    "set_name": "游戏资源-皮肤数据",
    "set_type": "sql",
    "set_sql": "select t1.skinid as skinid, t1.active_cnt / active_cnt_dau * 100 as active_cnt from( select sum(active_cnt) as active_cnt_dau, ${qffm_skin_hero_order} from mt_ads.ads_gamebi_roger_resource_cube_di where ${definition_type} AND ${grouping_name} AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND resource_type = 'skin' AND ${country} AND ${region} AND ${register_dur} AND ${pay_grade} AND ${skin_quality}) res , unnest(skinid, skin_active_cnt) as t1(skinid, active_cnt) where t1.active_cnt > 0",
    "wide_table": "mt_ads.ads_gamebi_roger_resource_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_resource_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_resource_cube_di"
    ],
    "placeholders": [
      "qffm_skin_hero_order",
      "definition_type",
      "grouping_name",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "register_dur",
      "pay_grade",
      "skin_quality"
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
        "variableName": "register_dur"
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
        "variableName": "skin_quality"
      },
      {
        "values": [
          "300060"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_skin_hero_order"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300054",
    "ds_schema": "ba",
    "set_name": "游戏资源-皮肤数据明细",
    "set_type": "sql",
    "set_sql": "select * from test.ads_skin_info_test a join ( select country_code from test.dim_country_new where ${definition_type} ) b on a.country = b.country_code where ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${pay_level} AND ${register_diff}  ",
    "wide_table": "test.ads_skin_info_test",
    "fact_tables": [
      "test.ads_skin_info_test",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_skin_info_test",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "pay_level",
      "register_diff"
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
        "variableName": "pay_level"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "register_diff"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300055",
    "ds_schema": "ba",
    "set_name": "游戏资源-英雄数据",
    "set_type": "sql",
    "set_sql": "select t1.heroid as heroid, t1.active_cnt / active_cnt_dau * 100 as active_cnt from( select sum(active_cnt) as active_cnt_dau, ${qffm_heroid_x} from mt_ads.ads_gamebi_roger_resource_cube_di where ${definition_type} AND ${grouping_name} AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND resource_type = 'hero' AND ${country} AND ${region} AND ${register_dur} AND ${pay_grade} AND ${skin_quality}) res , unnest(heroid, hero_active_cnt) as t1(heroid, active_cnt) where t1.active_cnt > 0",
    "wide_table": "mt_ads.ads_gamebi_roger_resource_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_resource_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_resource_cube_di"
    ],
    "placeholders": [
      "qffm_heroid_x",
      "definition_type",
      "grouping_name",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "register_dur",
      "pay_grade",
      "skin_quality"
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
        "variableName": "register_dur"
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
        "variableName": "skin_quality"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "skin_quality"
      },
      {
        "values": [
          "300195"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_heroid_x"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300056",
    "ds_schema": "ba",
    "set_name": "游戏资源-英雄数据明细",
    "set_type": "sql",
    "set_sql": "select logymd, [] as resource_array, 0 as active_cnt, 0 as resoure_active_cnt, 0 as resource_num from mt_ads.ads_gamebi_roger_resource_cube_di where ${logymd} group by logymd union all select logymd, resource_array, active_cnt, resoure_active_cnt, resource_num  from mt_ads.ads_gamebi_roger_resource_cube_di where ${definition_type} AND ${grouping_name} AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND resource_type = ' hero' AND ${country} AND ${region} AND ${register_dur} AND ${pay_grade} AND ${skin_quality}",
    "wide_table": "mt_ads.ads_gamebi_roger_resource_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_resource_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_resource_cube_di"
    ],
    "placeholders": [
      "logymd",
      "definition_type",
      "grouping_name",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "register_dur",
      "pay_grade",
      "skin_quality"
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
        "variableName": "register_dur"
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
        "variableName": "skin_quality"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300057",
    "ds_schema": "ba",
    "set_name": "配置信息-主要涉到dim_gamebi_special_config",
    "set_type": "sql",
    "set_sql": "SELECT * FROM ( SELECT config_type, config_id, config_name FROM mt_dim.dim_gamebi_special_config UNION ALL SELECT 'skin', skin_order, concat(skinid, '-', skin_name) FROM mt_dim.dim_gamebi_skin_config UNION ALL SELECT 'hero', hero_order, concat(heroid, '-', hero_name) FROM mt_dim.dim_gamebi_hero_config UNION ALL SELECT 'skin_level', skin_quality_id, skin_quality_name FROM mt_dim.dim_gamebi_skin_config GROUP BY skin_quality_id, skin_quality_name UNION SELECT config_type, config_id, config_name FROM mt_dim.dim_descimart_special_config WHERE appname = 'mlbb' ) res WHERE ${config_type}\n",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_gamebi_special_config",
      "mt_dim.dim_gamebi_skin_config",
      "mt_dim.dim_gamebi_hero_config",
      "mt_dim.dim_descimart_special_config"
    ],
    "tables": [
      "mt_dim.dim_gamebi_special_config",
      "mt_dim.dim_gamebi_skin_config",
      "mt_dim.dim_gamebi_hero_config",
      "mt_dim.dim_descimart_special_config"
    ],
    "placeholders": [
      "config_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "config_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300058",
    "ds_schema": "ba",
    "set_name": "竞技中心指标汇总大盘temp",
    "set_type": "sql",
    "set_sql": "select ${DYNAMIC_GROUPBY_DIMS}, sum(compet_act_cnt) as compet_act_cnt, sum(mlbb_act_cnt) as mlbb_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(compet_reten_cnt_2days) as compet_reten_cnt_2days, sum(compet_reten_cnt_7days) as compet_reten_cnt_7days, sum(compet_reten_cnt_30days) as compet_reten_cnt_30days from( select compet.logymd as logymd, compet.compet_appname, config.app_order, compet_act_cnt, compet_day_login_duration, compet_reten_cnt_2days, compet_reten_cnt_7days, compet_reten_cnt_30days, mlbb_act_cnt from ( select logymd, compet_appname, sum(compet_act_cnt) as compet_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(reten_cnt_2days) as compet_reten_cnt_2days, sum(reten_cnt_7days) as compet_reten_cnt_7days, sum(reten_cnt_30days) as compet_reten_cnt_30days from test.ads_mlbb_competitor_account_di where ${logymd} and ${compet_appname} and ${battle_level_range} and ${player_type} and ${day_last_bigranklvl} group by logymd, compet_appname) compet left join ( select logymd, sum(compet_act_cnt) as mlbb_act_cnt from test.ads_mlbb_competitor_account_di where ${logymd} and compet_appname = '大盘' and ${battle_level_range} and ${player_type} and ${day_last_bigranklvl} group by logymd) mlbb on compet.logymd = mlbb.logymd left join ( SELECT app_name, app_order FROM test.dim_gamebi_competitor_config WHERE logymd = ( SELECT MAX(logymd) FROM test.dim_gamebi_competitor_config)) config on compet.compet_appname = config.app_name) AS T1 group by ${DYNAMIC_GROUPBY_DIMS}",
    "wide_table": "test.ads_mlbb_competitor_account_di",
    "fact_tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_gamebi_competitor_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_gamebi_competitor_config"
    ],
    "placeholders": [
      "DYNAMIC_GROUPBY_DIMS",
      "logymd",
      "compet_appname",
      "battle_level_range",
      "player_type",
      "day_last_bigranklvl"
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
        "variableName": "compet_appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "player_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_level_range"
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
        "variableName": "day_last_bigranklvl"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      }
    ],
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [
      "region",
      "country",
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300059",
    "ds_schema": "ba",
    "set_name": "竞技中心指标汇总大盘区域",
    "set_type": "sql",
    "set_sql": "select ${DYNAMIC_GROUPBY_DIMS}, sum(compet_act_cnt) as compet_act_cnt, sum(mlbb_act_cnt) as mlbb_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(compet_reten_cnt_2days) as compet_reten_cnt_2days, sum(compet_reten_cnt_7days) as compet_reten_cnt_7days, sum(compet_reten_cnt_30days) as compet_reten_cnt_30days from( select compet.logymd as logymd, compet.region as region, CASE WHEN compet.compet_appname = '大盘' THEN 'MLBB' ELSE compet.compet_appname END as compet_appname, config.app_order, compet_act_cnt, compet_day_login_duration, compet_reten_cnt_2days, compet_reten_cnt_7days, compet_reten_cnt_30days, mlbb_act_cnt from ( select logymd, region, compet_appname, sum(compet_act_cnt) as compet_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(reten_cnt_2days) as compet_reten_cnt_2days, sum(reten_cnt_7days) as compet_reten_cnt_7days, sum(reten_cnt_30days) as compet_reten_cnt_30days from test.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${compet_appname} and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, region, compet_appname) compet left join ( select logymd, region, sum(compet_act_cnt) as mlbb_act_cnt from test.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and compet_appname = '大盘' and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, region) mlbb on compet.logymd = mlbb.logymd and compet.region = mlbb.region left join ( SELECT app_name, app_order FROM test.dim_gamebi_competitor_config WHERE logymd = ( SELECT MAX(logymd) FROM test.dim_gamebi_competitor_config)) config on compet.compet_appname = config.app_name) AS T1 group by ${DYNAMIC_GROUPBY_DIMS}",
    "wide_table": "test.ads_mlbb_competitor_account_di",
    "fact_tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_country_new",
      "test.dim_gamebi_competitor_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_mlbb_competitor_account_di",
      "test.dim_country_new",
      "test.dim_gamebi_competitor_config"
    ],
    "placeholders": [
      "DYNAMIC_GROUPBY_DIMS",
      "definition_type",
      "logymd",
      "compet_appname",
      "player_type",
      "country",
      "region",
      "battle_level_range",
      "day_last_bigranklvl"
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
        "variableName": "compet_appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "player_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_level_range"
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
        "variableName": "day_last_bigranklvl"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "definition_type"
      }
    ],
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300060",
    "ds_schema": "ba",
    "set_name": "游戏资源-英雄皮肤SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", heroid, \",'total'] as skinid,[\", resource_array, \",sum(resoure_active_cnt)] as skin_active_cnt\") from( select group_concat(concat(\"'\", skin_order), \"'\") as heroid, group_concat(concat(\"sum(resource_array[\" , skin_order, \"])\")) as resource_array from test.dim_gamebi_skin_config) tempView",
    "wide_table": "test.dim_gamebi_skin_config",
    "fact_tables": [
      "test.dim_gamebi_skin_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_skin_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300061",
    "ds_schema": "ba",
    "set_name": "竞技中心趋势图NEW",
    "set_type": "sql",
    "set_sql": "SELECT CASE WHEN ds0.logymd IS NOT NULL THEN ds0.logymd WHEN ds1.logymd IS NOT NULL THEN ds1.logymd END AS logymd, ds0.compet_appname, compet_act_cnt, compet_day_login_duration, compet_reten_cnt_2days, compet_reten_cnt_7days, compet_reten_cnt_30days, mlbb_act_cnt, mlbb_act_cnt_android, mlbb_day_login_duration, mlbb_reten_cnt_2days, mlbb_reten_cnt_7days, mlbb_reten_cnt_30days FROM ( SELECT logymd, compet_appname, SUM(compet_act_cnt) AS compet_act_cnt, SUM(compet_day_login_duration) AS compet_day_login_duration, SUM(reten_cnt_2days) AS compet_reten_cnt_2days, SUM(reten_cnt_7days) AS compet_reten_cnt_7days, SUM(reten_cnt_30days) AS compet_reten_cnt_30days FROM mt_ads.ads_gamebi_competitor_account_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${compet_appname} AND ${player_type} AND ${country} AND ${region} AND ${battle_level_range} AND ${day_last_bigranklvl} AND ${age_group} GROUP BY logymd, compet_appname ) ds0 FULL JOIN ( SELECT logymd, SUM(compet_act_cnt) AS mlbb_act_cnt, SUM(mlbb_act_cnt_android) as mlbb_act_cnt_android, SUM(compet_day_login_duration) AS mlbb_day_login_duration, SUM(reten_cnt_2days) AS mlbb_reten_cnt_2days, SUM(reten_cnt_7days) AS mlbb_reten_cnt_7days, SUM(reten_cnt_30days) AS mlbb_reten_cnt_30days FROM mt_ads.ads_gamebi_competitor_account_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND compet_appname = '大盘' AND ${player_type} AND ${country} AND ${region} AND ${battle_level_range} AND ${day_last_bigranklvl} AND ${age_group} GROUP BY logymd ) ds1 ON ds0.logymd = ds1.logymd\n",
    "wide_table": "mt_ads.ads_gamebi_competitor_account_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_competitor_account_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_competitor_account_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "compet_appname",
      "player_type",
      "country",
      "region",
      "battle_level_range",
      "day_last_bigranklvl",
      "age_group"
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
        "variableName": "compet_appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "player_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_level_range"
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
        "variableName": "day_last_bigranklvl"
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
        "variableName": "age_group"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300062",
    "ds_schema": "ba",
    "set_name": "竞技中心指标汇总NEW",
    "set_type": "sql",
    "set_sql": "SELECT ${DYNAMIC_GROUPBY_DIMS}, SUM(compet_act_cnt) AS compet_act_cnt, SUM(mlbb_act_cnt) AS mlbb_act_cnt, SUM(compet_day_login_duration) AS compet_day_login_duration, SUM(reten_cnt_2days) AS compet_reten_cnt_2days, SUM(reten_cnt_7days) AS compet_reten_cnt_7days, SUM(reten_cnt_30days) AS compet_reten_cnt_30days FROM mt_ads.ads_gamebi_competitor_account_di compet LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) dim ON compet.country = dim.country_code LEFT JOIN ( SELECT app_name, app_order FROM mt_dim.dim_gamebi_competitor_config WHERE logymd = ( SELECT MAX(logymd) FROM mt_dim.dim_gamebi_competitor_config ) ) config ON compet.compet_appname = config.app_name WHERE ${logymd} AND ${compet_appname} AND ${player_type} AND ${country} AND ${region} AND ${battle_level_range} AND ${day_last_bigranklvl} AND ${age_group} GROUP BY ${DYNAMIC_GROUPBY_DIMS}\n",
    "wide_table": "mt_ads.ads_gamebi_competitor_account_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_competitor_account_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country",
      "mt_dim.dim_gamebi_competitor_config"
    ],
    "tables": [
      "mt_ads.ads_gamebi_competitor_account_di",
      "mt_dim.dim_country",
      "mt_dim.dim_gamebi_competitor_config"
    ],
    "placeholders": [
      "DYNAMIC_GROUPBY_DIMS",
      "definition_type",
      "logymd",
      "compet_appname",
      "player_type",
      "country",
      "region",
      "battle_level_range",
      "day_last_bigranklvl",
      "age_group"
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
        "variableName": "compet_appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "player_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_level_range"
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
        "variableName": "day_last_bigranklvl"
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
        "variableName": "age_group"
      }
    ],
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300063",
    "ds_schema": "ba",
    "set_name": "维度配置表dim_gamebi_special_config",
    "set_type": "sql",
    "set_sql": "select * from mt_dim.dim_gamebi_special_config where ${config_type}",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_gamebi_special_config"
    ],
    "tables": [
      "mt_dim.dim_gamebi_special_config"
    ],
    "placeholders": [
      "config_type"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "config_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300064",
    "ds_schema": "ba",
    "set_name": "市场分析指标卡趋势图",
    "set_type": "sql",
    "set_sql": "select logymd, app_name, sum(st_mau) as st_mau, sum(st_downloads) as st_downloads, sum(st_income) as st_income from test.ads_gamebi_competitor_gamemarket_mi a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${app_name} and ${country} and ${region} group by logymd, app_name",
    "wide_table": "test.ads_gamebi_competitor_gamemarket_mi",
    "fact_tables": [
      "test.ads_gamebi_competitor_gamemarket_mi",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_competitor_gamemarket_mi",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "app_name",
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
        "variableName": "app_name"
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
    "dataset_id": "300065",
    "ds_schema": "ba",
    "set_name": "市场分析柱状堆积图-下载量",
    "set_type": "sql",
    "set_sql": "with t_mlbb_top5 as( select 'mlbb' as app_name, 0 as st_order union all( select app_name, ROW_NUMBER() OVER( ORDER BY st_downloads desc) AS st_order from( select app_name, sum(st_downloads) as st_downloads from ( select app_name, country, st_downloads from test.ads_gamebi_competitor_gamemarket_mf WHERE p = 'p' and logymd between '#{base_logymd_start}' and '#{base_logymd_end}' and app_name not in ('mlbb', 'st_gamemarket') and ${country}) a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${region} group by app_name) t limit 5)) select logymd, mlbb_top5.app_name, mlbb_top5.st_order, sum(st_downloads) as st_downloads from ( select app_name, st_order from t_mlbb_top5) mlbb_top5 left outer join ( select logymd, app_name, country, st_downloads from test.ads_gamebi_competitor_gamemarket_mf where p = 'p' and ${logymd} and app_name in ( select app_name from t_mlbb_top5) and ${country}) competitor on mlbb_top5.app_name = competitor.app_name left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) dim on competitor.country = dim.country_code where ${region} and logymd is not null group by logymd, mlbb_top5.app_name, mlbb_top5.st_order order by mlbb_top5.st_order",
    "wide_table": "test.ads_gamebi_competitor_gamemarket_mf",
    "fact_tables": [
      "test.ads_gamebi_competitor_gamemarket_mf",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_competitor_gamemarket_mf",
      "test.dim_country_new"
    ],
    "placeholders": [
      "country",
      "definition_type",
      "region",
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
    "dataset_id": "300066",
    "ds_schema": "ba",
    "set_name": "市场分析柱状堆积图-mau",
    "set_type": "sql",
    "set_sql": "with t_mlbb_top5 as( select 'mlbb' as app_name,0 as st_order union all ( select app_name,ROW_NUMBER() OVER (ORDER BY st_mau desc) AS st_order from ( select app_name, sum(st_mau) as st_mau from ( select app_name,country,st_mau from test.ads_gamebi_competitor_gamemarket_mf WHERE ${logymd} and app_name not in ('mlbb','st_gamemarket') and ${country}) a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type} ) b on a.country = b.country_code where ${region} group by app_name) t limit 5) ) select logymd, mlbb_top5.app_name, mlbb_top5.st_order, sum(st_mau) as st_mau from ( select app_name,st_order from t_mlbb_top5 ) mlbb_top5 left outer join ( select logymd,app_name,country,st_mau from test.ads_gamebi_competitor_gamemarket_mf where ${logymd} and app_name in (select app_name from t_mlbb_top5) and ${country} ) competitor on mlbb_top5.app_name = competitor.app_name left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type} ) dim on competitor.country = dim.country_code where ${region} group by logymd, mlbb_top5.app_name, mlbb_top5.st_order order by mlbb_top5.st_order",
    "wide_table": "test.ads_gamebi_competitor_gamemarket_mf",
    "fact_tables": [
      "test.ads_gamebi_competitor_gamemarket_mf",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_competitor_gamemarket_mf",
      "test.dim_country_new"
    ],
    "placeholders": [
      "logymd",
      "country",
      "definition_type",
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
    "dataset_id": "300067",
    "ds_schema": "ba",
    "set_name": "市场分析柱状堆积图-收入",
    "set_type": "sql",
    "set_sql": "with t_mlbb_top5 as( select 'mlbb' as app_name,0 as st_order union all ( select app_name,ROW_NUMBER() OVER (ORDER BY st_income desc) AS st_order from ( select app_name, sum(st_income) as st_income from ( select app_name,country,st_income from test.ads_gamebi_competitor_gamemarket_mf WHERE ${logymd} and app_name not in ('mlbb','st_gamemarket') and ${country}) a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type} ) b on a.country = b.country_code where ${region} group by app_name) t limit 5) ) select logymd, mlbb_top5.app_name, mlbb_top5.st_order, sum(st_income) as st_income from ( select app_name,st_order from t_mlbb_top5 ) mlbb_top5 left outer join ( select logymd,app_name,country,st_income from test.ads_gamebi_competitor_gamemarket_mf where ${logymd} and app_name in (select app_name from t_mlbb_top5) and ${country} ) competitor on mlbb_top5.app_name = competitor.app_name left outer join ( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type} ) dim on competitor.country = dim.country_code where ${region} group by logymd, mlbb_top5.app_name, mlbb_top5.st_order order by mlbb_top5.st_order",
    "wide_table": "test.ads_gamebi_competitor_gamemarket_mf",
    "fact_tables": [
      "test.ads_gamebi_competitor_gamemarket_mf",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_competitor_gamemarket_mf",
      "test.dim_country_new"
    ],
    "placeholders": [
      "logymd",
      "country",
      "definition_type",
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
    "dataset_id": "300068",
    "ds_schema": "ba",
    "set_name": "市场分析-市场TOP100游戏",
    "set_type": "sql",
    "set_sql": "with t_base_view as( select logymd, app_name, sum(st_downloads) as st_downloads, sum(st_mau) as st_mau, sum(st_income) as st_income from( select logymd, app_name, country, st_downloads, st_mau, st_income from mt_ads.ads_gamebi_competitor_gamemarket_mf WHERE p = 'p' and logymd between '#{base_logymd_start}' and '#{base_logymd_end}' and app_name not in ('st_gamemarket') and ${country}) a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${region} group by logymd, app_name), t_united_top100 as ( select app_name, st_mau, st_downloads, st_income from ( select app_name, st_mau, st_downloads, st_income, row_number() OVER ( ORDER BY st_mau DESC) AS st_mau_rn, row_number() OVER ( ORDER BY st_downloads DESC) AS st_downloads_rn, row_number() OVER ( ORDER BY st_income DESC) AS st_income_rn from ( SELECT app_name, avg(st_mau) as st_mau, avg(st_downloads) as st_downloads, avg(st_income) as st_income FROM t_base_view group by app_name) t) t where st_mau_rn <= 100 or st_downloads_rn <= 100 or st_income_rn <= 100), t_current_view as( select logymd, app_name, sum(st_downloads) as st_downloads, sum(st_mau) as st_mau, sum(st_income) as st_income from ( select logymd, app_name, country, st_downloads, st_mau, st_income from mt_ads.ads_gamebi_competitor_gamemarket_mf WHERE p = 'p' and ${logymd} and app_name not in ('st_gamemarket') and ${country}) a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${region} group by logymd, app_name), t_agg_month_view as ( select logymd, sum(st_mau) as st_mau, sum(st_downloads) as st_downloads, sum(st_income) as st_income from t_current_view where app_name in ( select app_name from t_united_top100) or app_name in ('潮汐守望者', '决胜巅峰', 'Watcher of Realms', 'Magic Chess: Go Go') group by logymd) SELECT 'ALL' as app_name, avg(st_mau) as st_mau, avg(st_downloads) as st_downloads, avg(st_income) as st_income from t_agg_month_view union select case when app_name = 'mlbb' then 'MLBB' else app_name end as app_name, avg(st_mau) as st_mau, avg(st_downloads) as st_downloads, avg(st_income) as st_income from t_current_view where app_name in ( select app_name from t_united_top100) or app_name in ('潮汐守望者', '决胜巅峰', 'Watcher of Realms', 'Magic Chess: Go Go') group by app_name",
    "wide_table": "mt_ads.ads_gamebi_competitor_gamemarket_mf",
    "fact_tables": [
      "mt_ads.ads_gamebi_competitor_gamemarket_mf"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_competitor_gamemarket_mf",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "country",
      "definition_type",
      "region",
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
    "dataset_id": "300069",
    "ds_schema": "ba",
    "set_name": "市场分析-MLBB重合top100游戏",
    "set_type": "sql",
    "set_sql": "with t_base_view as( select logymd, app_name, sum(compet_act_cnt) as compet_act_cnt, sum(mlbb_act_cnt) as mlbb_act_cnt from( select logymd, app_name, country, compet_act_cnt, mlbb_act_cnt from test.ads_gamebi_competitor_account_mi WHERE logymd between '#{base_logymd_start}' and '#{base_logymd_end}' and ${country}) a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${region} group by logymd, app_name ), t_top100_view as ( select app_name, compet_act_cnt from ( select app_name, compet_act_cnt, row_number() OVER ( ORDER BY compet_act_cnt DESC ) AS compet_act_cnt_rn from ( SELECT app_name, avg(compet_act_cnt) as compet_act_cnt FROM t_base_view group by app_name) t ) t where compet_act_cnt_rn <= 100 ), t_current_view as( select logymd, app_name, sum(compet_act_cnt) as compet_act_cnt, sum(mlbb_act_cnt) as mlbb_act_cnt from ( select logymd, app_name, country, compet_act_cnt, mlbb_act_cnt from test.ads_gamebi_competitor_account_mi WHERE ${logymd} and ${country} and app_name in (select app_name from t_top100_view )) a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type} ) b on a.country = b.country_code where ${region} group by logymd, app_name) SELECT app_name, avg(compet_act_cnt) as compet_act_cnt, sum(compet_act_cnt) / sum(mlbb_act_cnt) as compet_day_login_duration_avg FROM t_current_view group by app_name",
    "wide_table": "test.ads_gamebi_competitor_account_mi",
    "fact_tables": [
      "test.ads_gamebi_competitor_account_mi",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_competitor_account_mi",
      "test.dim_country_new"
    ],
    "placeholders": [
      "country",
      "definition_type",
      "region",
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
        "variableName": "base_logymd"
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
      "base_logymd"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300070",
    "ds_schema": "ba",
    "set_name": "舆情分析游戏名称配置",
    "set_type": "sql",
    "set_sql": "select distinct game_name from test.dim_gamebi_public_opinion_config where logymd = (select max(logymd) from test.dim_gamebi_public_opinion_config) and  is_attention = 1",
    "wide_table": "test.dim_gamebi_public_opinion_config",
    "fact_tables": [
      "test.dim_gamebi_public_opinion_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_public_opinion_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300071",
    "ds_schema": "ba",
    "set_name": "舆情分析游戏语言配置",
    "set_type": "sql",
    "set_sql": "select distinct language_en,language_zh from test.dim_gamebi_public_opinion_config where logymd = (select max(logymd) from test.dim_gamebi_public_opinion_config) and ${game_name}",
    "wide_table": "test.dim_gamebi_public_opinion_config",
    "fact_tables": [
      "test.dim_gamebi_public_opinion_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_public_opinion_config"
    ],
    "placeholders": [
      "game_name"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "game_name"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300072",
    "ds_schema": "ba",
    "set_name": "舆情分析关键词配置",
    "set_type": "sql",
    "set_sql": "select category1,category2,keyword_en from test.dim_gamebi_public_opinion_config where logymd = (select max(logymd) from test.dim_gamebi_public_opinion_config) and ${game_name} and ${language_en} group  by category1,category2,keyword_en",
    "wide_table": "test.dim_gamebi_public_opinion_config",
    "fact_tables": [
      "test.dim_gamebi_public_opinion_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_public_opinion_config"
    ],
    "placeholders": [
      "game_name",
      "language_en"
    ],
    "variables": [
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
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300073",
    "ds_schema": "ba",
    "set_name": "舆情分析一级关键字评论概况",
    "set_type": "sql",
    "set_sql": "select category1,sum(review_cnt) as review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =(select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = 'keyword' and ${logymd} and ${game_name} and ${language_en} and ${category1} and ${category2} and ${keyword_en} and ${star_level} group by category1",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [
      "logymd",
      "game_name",
      "language_en",
      "category1",
      "category2",
      "keyword_en",
      "star_level"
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
    "dataset_id": "300074",
    "ds_schema": "ba",
    "set_name": "市场分析指标卡折线图",
    "set_type": "sql",
    "set_sql": "select logymd, sum(case when app_name = 'mlbb' then st_mau else 0 end) as mlbb_st_mau, sum(case when app_name = 'st_gamemarket' then st_mau else 0 end) as st_gamemarket_st_mau, sum(case when app_name = 'mlbb' then st_downloads else 0 end) as mlbb_st_downloads, sum(case when app_name = 'st_gamemarket' then st_downloads else 0 end) as st_gamemarket_st_downloads, sum(case when app_name = 'mlbb' then st_income else 0 end) as mlbb_st_income, sum(case when app_name = 'st_gamemarket' then st_income else 0 end) as st_gamemarket_st_income, from mt_ads.ads_gamebi_competitor_gamemarket_mf a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where p = 'p' and ${logymd} and ${app_name} and ${country} and ${region} group by logymd",
    "wide_table": "mt_ads.ads_gamebi_competitor_gamemarket_mf",
    "fact_tables": [
      "mt_ads.ads_gamebi_competitor_gamemarket_mf"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_competitor_gamemarket_mf",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "app_name",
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
        "variableName": "app_name"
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
    "dataset_id": "300075",
    "ds_schema": "ba",
    "set_name": "舆情分析二级关键字榜单",
    "set_type": "sql",
    "set_sql": "select category2,review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =(select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = 'keyword' and ${logymd} and ${game_name} and ${language_en} and ${category1} and ${category2} and ${keyword_en} and ${star_level}",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [
      "logymd",
      "game_name",
      "language_en",
      "category1",
      "category2",
      "keyword_en",
      "star_level"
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
    "dataset_id": "300076",
    "ds_schema": "ba",
    "set_name": "舆情分析关键词评论趋势",
    "set_type": "sql",
    "set_sql": "select 'all' as keyword_type, logymd, sum(review_cnt) as review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = 'all' and ${logymd} and ${game_name} and ${language_en} and ${star_level} group by logymd union select 'keyword' as keyword_type, logymd, sum(review_cnt) as review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = 'keyword'  and ${logymd} and ${game_name} and ${language_en} and ${category1} and ${category2} and ${keyword_en} and ${star_level} group by logymd",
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
    "dataset_id": "300077",
    "ds_schema": "ba",
    "set_name": "舆情分析指标汇总",
    "set_type": "sql",
    "set_sql": "%{ #dims.isEmpty() ? 'select review_cnt, total_review_cnt from( select 1 as join_key, avg(review_cnt) as review_cnt from ( select logymd, sum(review_cnt) as review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = ''keyword'' and ${logymd} and ${game_name} and ${language_en} and ${category1} and ${category2} and ${keyword_en} and ${star_level} group by logymd) t) base left join ( select 1 as join_key, sum(review_cnt) as total_review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = ''all'' and ${logymd} and ${game_name} and ${language_en} and ${star_level}) total on base.join_key = total.join_key' : (#dims.contains('logymd') ? 'select ${DYNAMIC_GROUPBY_DIMS}, review_cnt, total_review_cnt from( select ${DYNAMIC_GROUPBY_DIMS}, sum(review_cnt) as review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = ''keyword'' and ${logymd} and ${game_name} and ${language_en} and ${category1} and ${category2} and ${keyword_en} and ${star_level} group by ${DYNAMIC_GROUPBY_DIMS}) base left join ( select logymd as total_logymd, sum(review_cnt) as total_review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = ''all'' and ${logymd} and ${game_name} and ${language_en} and ${star_level} group by logymd) total on base.logymd = total.total_logymd' : 'select ${DYNAMIC_GROUPBY_DIMS}, review_cnt, total_review_cnt from( select ${DYNAMIC_GROUPBY_DIMS}, 1 as join_key, avg(review_cnt) as review_cnt from ( select logymd, ${DYNAMIC_GROUPBY_DIMS}, sum(review_cnt) as review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = ''keyword'' and ${logymd} and ${game_name} and ${language_en} and ${category1} and ${category2} and ${keyword_en} and ${star_level} group by logymd, ${DYNAMIC_GROUPBY_DIMS}) t group by ${DYNAMIC_GROUPBY_DIMS}) base left join ( select 1 as join_key, sum(review_cnt) as total_review_cnt from `test`.`ads_gamebi_public_opinion_keyword_df` where dt =( select max(dt) from `test`.`ads_gamebi_public_opinion_keyword_df`) and granularity_type = ''all'' and ${logymd} and ${game_name} and ${language_en} and ${star_level}) total on base.join_key = total.join_key')}",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [],
    "tables": [],
    "placeholders": [
      "logymd",
      "game_name",
      "language_en",
      "category1",
      "category2",
      "keyword_en",
      "star_level",
      "DYNAMIC_GROUPBY_DIMS"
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
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300078",
    "ds_schema": "ba",
    "set_name": "国家概览竞品相关指标",
    "set_type": "sql",
    "set_sql": "%{'monthly'.equals(#params.dateType) ? 'WITH base_data as ( SELECT last_day(concat(logymd, ''-01'')) AS logymd, country, SUM(compet_act_cnt) AS compet_act_cnt, SUM(mlbb_act_cnt) AS mlbb_act_cnt, SUM(IF(app_name = ''Honor of Kings'', compet_act_cnt, NULL)) AS hok_compet_act_cnt, SUM(IF(app_name = ''FreeFire'', compet_act_cnt, NULL)) AS freefire_compet_act_cnt, SUM(IF(app_name = ''Honor of Kings'', mlbb_act_cnt, NULL)) AS hok_mlbb_act_cnt, SUM(IF(app_name = ''FreeFire'', mlbb_act_cnt, NULL)) AS freefire_mlbb_act_cnt, SUM(reten_cnt_7days) AS reten_cnt_7days, SUM(compet_act_cnt_month) AS compet_act_cnt_month, SUM(IF(app_name = ''Honor of Kings'', reten_cnt_7days, NULL)) AS hok_reten_cnt_7days, SUM(IF(app_name = ''FreeFire'', reten_cnt_7days, NULL)) AS freefire_reten_cnt_7days, SUM(IF(app_name = ''Honor of Kings'', compet_act_cnt_month, NULL)) AS hok_compet_act_cnt_month, SUM(IF(app_name = ''FreeFire'', compet_act_cnt_month, NULL)) AS freefire_compet_act_cnt_month FROM mt_ads.ads_gamebi_competitor_account_mi WHERE ${country} GROUP BY logymd, country ) SELECT substr(logymd, 1, 7) as logymd, country, compet_act_cnt, mlbb_act_cnt, hok_compet_act_cnt, freefire_compet_act_cnt, hok_mlbb_act_cnt, freefire_mlbb_act_cnt, reten_cnt_7days, compet_act_cnt_month, hok_reten_cnt_7days, freefire_reten_cnt_7days, hok_compet_act_cnt_month, freefire_compet_act_cnt_month FROM base_data WHERE ${logymd}' : 'select logymd, country, SUM(compet_act_cnt) as compet_act_cnt, SUM(mlbb_act_cnt) as mlbb_act_cnt, SUM(if(compet_appname = ''Honor of Kings'', compet_act_cnt, null)) AS hok_compet_act_cnt, SUM(if(compet_appname = ''FreeFire'', compet_act_cnt, null)) AS freefire_compet_act_cnt, SUM(if(compet_appname = ''Honor of Kings'', mlbb_act_cnt, null)) AS hok_mlbb_act_cnt, SUM(if(compet_appname = ''FreeFire'', mlbb_act_cnt, null)) AS freefire_mlbb_act_cnt, SUM(reten_cnt_7days) as reten_cnt_7days, SUM(if(compet_appname = ''Honor of Kings'', reten_cnt_7days, null)) AS hok_reten_cnt_7days, SUM(if(compet_appname = ''FreeFire'', reten_cnt_7days, null)) AS freefire_reten_cnt_7days from mt_ads.ads_gamebi_competitor_account_di WHERE ${logymd} and ${country} group by logymd,country'}",
    "wide_table": "mt_ads.ads_gamebi_competitor_account_mi",
    "fact_tables": [
      "mt_ads.ads_gamebi_competitor_account_mi",
      "mt_ads.ads_gamebi_competitor_account_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_competitor_account_mi",
      "mt_ads.ads_gamebi_competitor_account_di"
    ],
    "placeholders": [
      "country",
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
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300079",
    "ds_schema": "ba",
    "set_name": "国家概览一级指标",
    "set_type": "sql",
    "set_sql": "%{'rollUpTotalSQL'.equals(#params.sqlType) && #params.dims.isEmpty()  ? 'select date_range as logymd, sum(active_cnt)/ substr(logymd, 9, 2) as active_cnt_month, sum(active_cnt_30days)/ substr(logymd, 9, 2) as active_cnt_30days_month, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days,sum(recurring_cnt_30days)/substr(logymd, 9, 2) as recurring_cnt_30days_month, sum(recurring_cnt_14days) as recurring_cnt_14days, sum(recurring_cnt_14days)/substr(logymd, 9, 2) as recurring_cnt_14days_month,sum(nologin_cnt_30days) as nologin_cnt_30days, sum(active_cnt_period) as active_cnt_period, sum(pay_cnt_period) as pay_cnt_period, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(recurring_14days_reten_cnt[1]) as recurring_14days_day1, sum(recurring_14days_reten_cnt[2]) as recurring_14days_day2, sum(recurring_14days_reten_cnt[3]) as recurring_14days_day3, sum(recurring_14days_reten_cnt[4]) as recurring_14days_day7, sum(recurring_14days_reten_cnt[5]) as recurring_14days_day14, sum(recurring_14days_reten_cnt[6]) as recurring_14days_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} group by date_range, logymd' : 'select date_range as logymd, country, sum(active_cnt)/ substr(logymd, 9, 2) as active_cnt_month, sum(active_cnt_30days)/ substr(logymd, 9, 2) as active_cnt_30days_month, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days,sum(recurring_cnt_30days)/substr(logymd, 9, 2) as recurring_cnt_30days_month, sum(recurring_cnt_14days) as recurring_cnt_14days, sum(recurring_cnt_14days)/substr(logymd, 9, 2) as recurring_cnt_14days_month,sum(nologin_cnt_30days) as nologin_cnt_30days, sum(active_cnt_period) as active_cnt_period, sum(pay_cnt_period) as pay_cnt_period, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(recurring_14days_reten_cnt[1]) as recurring_14days_day1, sum(recurring_14days_reten_cnt[2]) as recurring_14days_day2, sum(recurring_14days_reten_cnt[3]) as recurring_14days_day3, sum(recurring_14days_reten_cnt[4]) as recurring_14days_day7, sum(recurring_14days_reten_cnt[5]) as recurring_14days_day14, sum(recurring_14days_reten_cnt[6]) as recurring_14days_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} group by date_range, logymd, country'}",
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
      "date_type",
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
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300080",
    "ds_schema": "ba",
    "set_name": "国家概览二级指标",
    "set_type": "sql",
    "set_sql": "%{'rollUpTotalSQL'.equals(#params.sqlType) && #params.dims.isEmpty()  ? 'select date_range as logymd, sum(indicator_map[''battle_cnt_lvl9'']) as battle_cnt_lvl9 , sum(indicator_map[''carden_battle_cnt'']) as carden_battle_cnt , sum(indicator_map[''carden_battle_cnt_high'']) as carden_battle_cnt_high , sum(indicator_map[''carden_battle_cnt_hightall'']) as carden_battle_cnt_hightall , sum(indicator_map[''carden_battle_cnt_low'']) as carden_battle_cnt_low , sum(indicator_map[''carden_battle_cnt_mid'']) as carden_battle_cnt_mid , sum(indicator_map[''carden_caton_cnt'']) as carden_caton_cnt , sum(indicator_map[''carden_caton_cnt_high'']) as carden_caton_cnt_high , sum(indicator_map[''carden_caton_cnt_hightall'']) as carden_caton_cnt_hightall , sum(indicator_map[''carden_caton_cnt_low'']) as carden_caton_cnt_low , sum(indicator_map[''carden_caton_cnt_mid'']) as carden_caton_cnt_mid , sum(indicator_map[''download_complete_cnt'']) as download_complete_cnt , sum(indicator_map[''download_login_cnt'']) as download_login_cnt , sum(indicator_map[''elec_battle_cnt'']) as elec_battle_cnt , sum(indicator_map[''elec_battle_cnt_high'']) as elec_battle_cnt_high , sum(indicator_map[''elec_battle_cnt_hightall'']) as elec_battle_cnt_hightall , sum(indicator_map[''elec_battle_cnt_low'']) as elec_battle_cnt_low , sum(indicator_map[''elec_battle_cnt_mid'']) as elec_battle_cnt_mid , sum(indicator_map[''elec_ma'']) as elec_ma , sum(indicator_map[''elec_ma_high'']) as elec_ma_high , sum(indicator_map[''elec_ma_hightall'']) as elec_ma_hightall , sum(indicator_map[''elec_ma_low'']) as elec_ma_low , sum(indicator_map[''elec_ma_mid'']) as elec_ma_mid , sum(indicator_map[''login_auth_cnt'']) as login_auth_cnt , sum(indicator_map[''login_sucess_cnt'']) as login_sucess_cnt , sum(indicator_map[''magic_battle_cnt_lvl9'']) as magic_battle_cnt_lvl9 , sum(indicator_map[''memory_battle_cnt'']) as memory_battle_cnt , sum(indicator_map[''memory_battle_cnt_1g'']) as memory_battle_cnt_1g , sum(indicator_map[''memory_battle_cnt_2g_32bit'']) as memory_battle_cnt_2g_32bit , sum(indicator_map[''memory_battle_cnt_2g_64bit'']) as memory_battle_cnt_2g_64bit , sum(indicator_map[''memory_battle_cnt_6g'']) as memory_battle_cnt_6g , sum(indicator_map[''memory_battle_cnt_6g_greater'']) as memory_battle_cnt_6g_greater , sum(indicator_map[''memory_pss'']) as memory_pss , sum(indicator_map[''memory_pss_1g'']) as memory_pss_1g , sum(indicator_map[''memory_pss_2g_32bit'']) as memory_pss_2g_32bit , sum(indicator_map[''memory_pss_2g_64bit'']) as memory_pss_2g_64bit , sum(indicator_map[''memory_pss_6g'']) as memory_pss_6g , sum(indicator_map[''memory_pss_6g_greater'']) as memory_pss_6g_greater , sum(indicator_map[''network_battle_cnt'']) as network_battle_cnt , sum(indicator_map[''network_stdping_cnt'']) as network_stdping_cnt , sum(indicator_map[''pure_register_cnt'']) as pure_register_cnt , sum(indicator_map[''ranklevel_grandmaster_cnt'']) as ranklevel_grandmaster_cnt , sum(indicator_map[''ranklevel_master_cnt'']) as ranklevel_master_cnt , sum(indicator_map[''magic_battle_avg_dau'']) as magic_battle_avg_dau from test.ads_gamebi_roger_secondary_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} group by date_range, logymd' : ' select date_range as logymd, country, sum(indicator_map[''battle_cnt_lvl9'']) as battle_cnt_lvl9 , sum(indicator_map[''carden_battle_cnt'']) as carden_battle_cnt , sum(indicator_map[''carden_battle_cnt_high'']) as carden_battle_cnt_high , sum(indicator_map[''carden_battle_cnt_hightall'']) as carden_battle_cnt_hightall , sum(indicator_map[''carden_battle_cnt_low'']) as carden_battle_cnt_low , sum(indicator_map[''carden_battle_cnt_mid'']) as carden_battle_cnt_mid , sum(indicator_map[''carden_caton_cnt'']) as carden_caton_cnt , sum(indicator_map[''carden_caton_cnt_high'']) as carden_caton_cnt_high , sum(indicator_map[''carden_caton_cnt_hightall'']) as carden_caton_cnt_hightall , sum(indicator_map[''carden_caton_cnt_low'']) as carden_caton_cnt_low , sum(indicator_map[''carden_caton_cnt_mid'']) as carden_caton_cnt_mid , sum(indicator_map[''download_complete_cnt'']) as download_complete_cnt , sum(indicator_map[''download_login_cnt'']) as download_login_cnt , sum(indicator_map[''elec_battle_cnt'']) as elec_battle_cnt , sum(indicator_map[''elec_battle_cnt_high'']) as elec_battle_cnt_high , sum(indicator_map[''elec_battle_cnt_hightall'']) as elec_battle_cnt_hightall , sum(indicator_map[''elec_battle_cnt_low'']) as elec_battle_cnt_low , sum(indicator_map[''elec_battle_cnt_mid'']) as elec_battle_cnt_mid , sum(indicator_map[''elec_ma'']) as elec_ma , sum(indicator_map[''elec_ma_high'']) as elec_ma_high , sum(indicator_map[''elec_ma_hightall'']) as elec_ma_hightall , sum(indicator_map[''elec_ma_low'']) as elec_ma_low , sum(indicator_map[''elec_ma_mid'']) as elec_ma_mid , sum(indicator_map[''login_auth_cnt'']) as login_auth_cnt , sum(indicator_map[''login_sucess_cnt'']) as login_sucess_cnt , sum(indicator_map[''magic_battle_cnt_lvl9'']) as magic_battle_cnt_lvl9 , sum(indicator_map[''memory_battle_cnt'']) as memory_battle_cnt , sum(indicator_map[''memory_battle_cnt_1g'']) as memory_battle_cnt_1g , sum(indicator_map[''memory_battle_cnt_2g_32bit'']) as memory_battle_cnt_2g_32bit , sum(indicator_map[''memory_battle_cnt_2g_64bit'']) as memory_battle_cnt_2g_64bit , sum(indicator_map[''memory_battle_cnt_6g'']) as memory_battle_cnt_6g , sum(indicator_map[''memory_battle_cnt_6g_greater'']) as memory_battle_cnt_6g_greater , sum(indicator_map[''memory_pss'']) as memory_pss , sum(indicator_map[''memory_pss_1g'']) as memory_pss_1g , sum(indicator_map[''memory_pss_2g_32bit'']) as memory_pss_2g_32bit , sum(indicator_map[''memory_pss_2g_64bit'']) as memory_pss_2g_64bit , sum(indicator_map[''memory_pss_6g'']) as memory_pss_6g , sum(indicator_map[''memory_pss_6g_greater'']) as memory_pss_6g_greater , sum(indicator_map[''network_battle_cnt'']) as network_battle_cnt , sum(indicator_map[''network_stdping_cnt'']) as network_stdping_cnt , sum(indicator_map[''pure_register_cnt'']) as pure_register_cnt , sum(indicator_map[''ranklevel_grandmaster_cnt'']) as ranklevel_grandmaster_cnt , sum(indicator_map[''ranklevel_master_cnt'']) as ranklevel_master_cnt , sum(indicator_map[''magic_battle_avg_dau'']) as magic_battle_avg_dau from test.ads_gamebi_roger_secondary_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} group by date_range, logymd, country'}",
    "wide_table": "test.ads_gamebi_roger_secondary_di",
    "fact_tables": [
      "test.ads_gamebi_roger_secondary_di"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_roger_secondary_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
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
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300085",
    "ds_schema": "ba",
    "set_name": "用户留存ltv数据集",
    "set_type": "sql",
    "set_sql": "select ${DYNAMIC_GROUPBY_DIMS}, sum(register_reten_cnt[1]) as register_reten_cnt, sum(register_charge_amt[30]) as register_charge_day30, sum(register_charge_amt[31]) as register_charge_day60, sum(register_charge_amt[32]) as register_charge_day90, sum(register_charge_amt[33]) as register_charge_day180, sum(pure_reten_cnt[1]) as pure_reten_day1, sum(pure_reten_cnt[2]) as pure_reten_day2, sum(pure_reten_cnt[7]) as pure_reten_day7, sum(pure_reten_cnt[30]) as pure_reten_day30, sum(old_reten_cnt[1]) as old_reten_day1, sum(old_reten_cnt[2]) as old_reten_day2, sum(old_reten_cnt[7]) as old_reten_day7, sum(old_reten_cnt[30]) as old_reten_day30, sum(active_reten_cnt[1]) as active_reten_day1, sum(active_reten_cnt[2]) as active_reten_day2, sum(active_reten_cnt[7]) as active_reten_day7, sum(active_reten_cnt[30]) as active_reten_day30, sum(recurring_reten_cnt[1]) as recurring_reten_day1, sum(recurring_reten_cnt[2]) as recurring_reten_day2, sum(recurring_reten_cnt[7]) as recurring_reten_day7, sum(recurring_reten_cnt[30]) as recurring_reten_day30 from test.ads_decismart_reten_ltv_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by ${DYNAMIC_GROUPBY_DIMS}",
    "wide_table": "test.ads_decismart_reten_ltv_di",
    "fact_tables": [
      "test.ads_decismart_reten_ltv_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_reten_ltv_di",
      "test.dim_country_new"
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
      "network_group"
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
      }
    ],
    "unmatched_placeholders": [
      "DYNAMIC_GROUPBY_DIMS"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300086",
    "ds_schema": "ba",
    "set_name": "用户分析一级指标数据集",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(nologin_cnt_14days) as nologin_cnt_14days, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(online_dur) as online_dur, sum(new_active_cnt) as new_active_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(recurring_cnt_14days) as recurring_cnt_14days, sum(active_cnt_period) as active_cnt_period, sum(if(network_group = 1, register_cnt, null)) as natural_register_cnt, sum(if(network_group = 2, register_cnt, null)) as non_natural_register_cnt, sum(register_cnt_total) as register_cnt_total, sum(lose_cnt_7ds) as lose_cnt_7ds, sum(active_cnt_7ds) as active_cnt_7ds, sum(lose_cnt_30ds) as lose_cnt_30ds, sum(active_cnt_30ds) as active_cnt_30ds from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by date_range ${pushdown_dims}",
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
      "network_group"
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
      }
    ],
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300087",
    "ds_schema": "ba",
    "set_name": "国家概览二级指标cube",
    "set_type": "sql",
    "set_sql": "select date_range as logymd,appname,granularity_type,date_type,grouping_name,definition_type,region,country,network,indicator_map from mt_ads.ads_gamebi_roger_secondary_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${definition_type} and ${grouping_name}",
    "wide_table": "mt_ads.ads_gamebi_roger_secondary_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_secondary_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_secondary_cube_di"
    ],
    "placeholders": [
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
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300088",
    "ds_schema": "ba",
    "set_name": "用户分析一级指标MAU数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(active_cnt_period) as active_cnt_period from test.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by date_range",
    "wide_table": "test.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "test.ads_gamebi_roger_primary_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_gamebi_roger_primary_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
      "network_group"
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
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300089",
    "ds_schema": "ba",
    "set_name": "收入分析cube表数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, network_group, pay_grade, register_dur, 2usd_pay_cnt, 2usd_pay_cnt * substr(logymd, 9, 2) as 2usd_pay_cnt_month, actual_pay_amt, pay_amt, pay_cnt, active_cnt, active_register_pay_30d_cnt, active_register_30d_cnt, active_pay_30d_cnt, his_pay_active_cnt, first_pay_cnt, add_diamond_amt, sub_diamond_amt, add_diamond_email_amt from mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur}",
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
    "dataset_id": "300090",
    "ds_schema": "ba",
    "set_name": "收入分析付费等级数据集",
    "set_type": "sql",
    "set_sql": "SELECT date_range AS logymd, pay_grade, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt FROM mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur} group by date_range,pay_grade",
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
    "dataset_id": "300091",
    "ds_schema": "ba",
    "set_name": "收入分析消耗来源数据集",
    "set_type": "sql",
    "set_sql": " select logymd, t1.sub_diamond_operate, sum(pay_amt_total) as pay_amt_total, sum(t1.sub_diamond_operate_amt) as sub_diamond_operate_amt, sum(t1.sub_diamond_operate_cnt) as sub_diamond_operate_cnt from( select logymd, ${qqfm_sub_diamond_operate}, sub_diamond_amt as pay_amt_total from mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur}) res, unnest(sub_diamond_operate, sub_diamond_operate_amt, sub_diamond_operate_cnt) as t1(sub_diamond_operate, sub_diamond_operate_amt, sub_diamond_operate_cnt) where t1.sub_diamond_operate > 0 group by logymd,t1.sub_diamond_operate",
    "wide_table": "mt_ads.ads_decismart_pay_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "placeholders": [
      "qqfm_sub_diamond_operate",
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
      },
      {
        "values": [
          "300096"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qqfm_sub_diamond_operate"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300092",
    "ds_schema": "ba",
    "set_name": "收入分析充值渠道数据集",
    "set_type": "sql",
    "set_sql": "select logymd, t1.pay_channel as pay_channel, sum(pay_amt_total) as pay_amt_total, sum(t1.pay_channel_amt) pay_channel_amt, sum(t1.pay_channel_cnt) pay_channel_cnt from( select logymd, ${qffm_pay_channel}, pay_amt as pay_amt_total from mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur}) res, unnest(pay_channel, pay_channel_amt, pay_channel_cnt) as t1(pay_channel, pay_channel_amt, pay_channel_cnt) where t1.pay_channel > 0 group by logymd, t1.pay_channel",
    "wide_table": "mt_ads.ads_decismart_pay_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "placeholders": [
      "qffm_pay_channel",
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
      },
      {
        "values": [
          "300095"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_pay_channel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300093",
    "ds_schema": "ba",
    "set_name": "收入分析付费项目数据集",
    "set_type": "sql",
    "set_sql": "select logymd, t1.pay_iap, sum(pay_amt_total) as pay_amt_total, sum(t1.pay_iap_amt) as pay_iap_amt, sum(t1.pay_iap_cnt) as pay_iap_cnt from( select logymd, ${qffm_pay_iap}, pay_amt as pay_amt_total from mt_ads.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur}) res, unnest(pay_iap, pay_iap_amt, pay_iap_cnt) as t1(pay_iap, pay_iap_amt, pay_iap_cnt) where t1.pay_iap > 0 group by logymd,t1.pay_iap",
    "wide_table": "mt_ads.ads_decismart_pay_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_pay_cube_di"
    ],
    "placeholders": [
      "qffm_pay_iap",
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
      },
      {
        "values": [
          "300097"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_pay_iap"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300094",
    "ds_schema": "ba",
    "set_name": "收入分析cube表指标卡",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(pay_amt) as pay_amt, sum(pay_cnt) as pay_cnt from test.ads_decismart_pay_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${amt_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${network_group} and ${pay_grade} and ${register_dur} group by date_range",
    "wide_table": "test.ads_decismart_pay_cube_di",
    "fact_tables": [
      "test.ads_decismart_pay_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_pay_cube_di"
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
    "dataset_id": "300095",
    "ds_schema": "ba",
    "set_name": "收入概览-充值渠道SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as pay_channel,[\", pay_channel_amt, \",pay_amt] as pay_channel_amt,[\", pay_channel_cnt, \",pay_cnt] as pay_channel_cnt\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"pay_channel_amt[\" , config_id, \"]\")) as pay_channel_amt, group_concat(concat(\"pay_channel_cnt[\" , config_id, \"]\")) as pay_channel_cnt from test.dim_gamebi_special_config where config_type = 'pay_channel') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300096",
    "ds_schema": "ba",
    "set_name": "收入概览-消耗来源SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as sub_diamond_operate,[\", sub_diamond_operate_amt, \",sub_diamond_amt] as sub_diamond_operate_amt,[\", sub_diamond_operate_cnt, \",sub_diamond_cnt] as sub_diamond_operate_cnt\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"sub_diamond_operate_amt[\" , config_id, \"]\")) as sub_diamond_operate_amt, group_concat(concat(\"sub_diamond_operate_cnt[\" , config_id, \"]\")) as sub_diamond_operate_cnt from test.dim_gamebi_special_config where config_type = 'sub_diamond_operate') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300097",
    "ds_schema": "ba",
    "set_name": "收入概览-付费项目SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as pay_iap,[\", pay_iap_amt, \",pay_amt] as pay_iap_amt,[\", pay_iap_cnt, \",pay_cnt] as pay_iap_cnt\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"pay_iap_amt[\" , config_id, \"]\")) as pay_iap_amt, group_concat(concat(\"pay_iap_cnt[\" , config_id, \"]\")) as pay_iap_cnt from test.dim_gamebi_special_config where config_type = 'pay_iap') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300098",
    "ds_schema": "ba",
    "set_name": "底层基础概览cube表-指标卡趋势图数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(array_sum(carden_caton_cnt)) as carden_caton_cnt, sum(array_sum(carden_battle_cnt)) as carden_battle_cnt, sum(array_sum(rendering_std_total)) as rendering_std_total, sum(array_sum(rendering_battle_cnt)) as rendering_battle_cnt, sum(array_sum(rendering_fill_total)) as rendering_fill_total, sum(network_stdping_cnt) as network_stdping_cnt, sum(network_battle_cnt) as network_battle_cnt, sum(login_sucess_cnt) as login_sucess_cnt, sum(if(login_sucess_cnt is not null, login_auth_cnt, null)) as login_auth_cnt, sum(array_sum(user_storage_download_complete_cnt)) as user_storage_download_complete_cnt, sum(array_sum(user_download_login_cnt)) as user_download_login_cnt from mt_ads_pre.ads_decismart_performance_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${zone} group by date_range",
    "wide_table": "mt_ads_pre.ads_decismart_performance_cube_di",
    "fact_tables": [
      "mt_ads_pre.ads_decismart_performance_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_pre.ads_decismart_performance_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone"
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
        "variableName": "zone"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300099",
    "ds_schema": "ba",
    "set_name": "底层基础概览cube表数据集",
    "set_type": "sql",
    "set_sql": "SELECT date_range AS logymd, region, country, zone, array_sum(rendering_std_total) AS rendering_std_total, array_sum(rendering_battle_cnt) AS rendering_battle_cnt, array_sum(rendering_fill_total) AS rendering_fill_total, array_sum(carden_caton_cnt) AS carden_caton_cnt, array_sum(carden_battle_cnt) AS carden_battle_cnt, array_sum(memory_pss_total) AS memory_pss_total, array_sum(memory_battle_cnt) AS memory_battle_cnt, array_sum(temperature_total) AS temperature_total, ping_total, network_stdping_cnt, network_battle_cnt, reconnect_cnt, reconnect_battle_cnt, battle_begin_cnt, match_suc_cnt, match_trace_cnt, array_sum(user_storage_download_complete_cnt) AS user_storage_download_complete_cnt, array_sum(user_download_login_cnt) AS user_download_login_cnt, step40_cnt, step44_cnt, check_duration_mid, check_duration_75, noreslv_cnt, noreslv_total_cnt, login_sucess_cnt, IF(login_sucess_cnt IS NOT NULL, login_auth_cnt, NULL) AS login_auth_cnt, logintime_total_cnt, logintime_cnt, score_net, network_stdping_cnt_30d, loading_cnt, loading_total_cnt, checking_step_1, checking_step_2, checking_step_3 FROM mt_ads.ads_decismart_performance_cube_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${definition_type} AND ${grouping_name} AND ${country} AND ${region} AND ${zone}",
    "wide_table": "mt_ads.ads_decismart_performance_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_performance_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_performance_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone"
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
        "variableName": "zone"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300100",
    "ds_schema": "ba",
    "set_name": "底层基础概览-维度下钻-机型数据集",
    "set_type": "sql",
    "set_sql": "select logymd, model_type, rendering_std_role_cnt_total, t1.rendering_std_role_cnt, t1.rendering_std_total, t1.rendering_battle_cnt from( select logymd, array_sum(rendering_std_role_cnt) as rendering_std_role_cnt_total, ${qffm_model_type_x} from test.ads_decismart_performance_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${zone}) res, unnest(model_type_arr, rendering_std_total, rendering_battle_cnt,rendering_std_role_cnt) as t1(model_type, rendering_std_total, rendering_battle_cnt,rendering_std_role_cnt) where ${model_type}",
    "wide_table": "test.ads_decismart_performance_cube_di",
    "fact_tables": [
      "test.ads_decismart_performance_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_performance_cube_di"
    ],
    "placeholders": [
      "qffm_model_type_x",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone",
      "model_type"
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
        "variableName": "zone"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "model_type"
      },
      {
        "values": [
          "300103"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_model_type_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300101",
    "ds_schema": "ba",
    "set_name": "底层基础概览cube表-关联指标分析-性能数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, carden_caton_cnt, carden_battle_cnt, memory_pss_total, memory_battle_cnt, temperature_total, rendering_battle_cnt, elec_ma, elec_battle_cnt from mt_ads.ads_decismart_performance_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${zone}",
    "wide_table": "mt_ads.ads_decismart_performance_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_performance_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_performance_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone"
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
        "variableName": "zone"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300102",
    "ds_schema": "ba",
    "set_name": "底层基础概览包体cube表数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, zone, avg_space, mid_space, 75mid_space from test.ads_decismart_gamepackage_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${zone} and ${model_storage} and ${package_grade}",
    "wide_table": "test.ads_decismart_gamepackage_cube_di",
    "fact_tables": [
      "test.ads_decismart_gamepackage_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_gamepackage_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone",
      "model_storage",
      "package_grade"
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
        "variableName": "zone"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "model_storage"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "package_grade"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300103",
    "ds_schema": "ba",
    "set_name": "底层基础概览-关联指标分析-性能SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as model_type_arr,[\", rendering_std_total, \",array_sum(rendering_std_total)] as rendering_std_total,[\", rendering_battle_cnt, \",array_sum(rendering_battle_cnt)] as rendering_battle_cnt,[\", rendering_std_role_cnt, \",array_sum(rendering_std_role_cnt)] as rendering_std_role_cnt\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"rendering_std_total[\" , config_id, \"]\")) as rendering_std_total, group_concat(concat(\"rendering_battle_cnt[\" , config_id, \"]\")) as rendering_battle_cnt, group_concat(concat(\"rendering_std_role_cnt[\" , config_id, \"]\")) as rendering_std_role_cnt from test.dim_gamebi_special_config where config_type = 'model_type') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300104",
    "ds_schema": "ba",
    "set_name": "底层基础概览-维度下钻-增量下载完成率新老用户数据集",
    "set_type": "sql",
    "set_sql": "select logymd, user_type, user_download_login_cnt_total, t1.user_storage_download_complete_cnt, t1.user_download_login_cnt from( select logymd, array_sum(user_download_login_cnt) as user_download_login_cnt_total, ${qffm_user_type_x} from test.ads_decismart_performance_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${zone}) res, unnest(user_type_arr, user_storage_download_complete_cnt, user_download_login_cnt) as t1(user_type, user_storage_download_complete_cnt, user_download_login_cnt) where ${user_type}",
    "wide_table": "test.ads_decismart_performance_cube_di",
    "fact_tables": [
      "test.ads_decismart_performance_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_performance_cube_di"
    ],
    "placeholders": [
      "qffm_user_type_x",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone",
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
        "variableName": "zone"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "user_type"
      },
      {
        "values": [
          "300106"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_user_type_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300105",
    "ds_schema": "ba",
    "set_name": "红黄线数据集",
    "set_type": "sql",
    "set_sql": "select logymd, metric, config_type, config_id, red_line, yellow_line from test.dim_yellow_red_line_df where dt =( select max(dt) from test.dim_yellow_red_line_df) and ${logymd} and ${metric} and ${config_type} and ${config_id} and ${zone}",
    "wide_table": "test.dim_yellow_red_line_df",
    "fact_tables": [
      "test.dim_yellow_red_line_df"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_yellow_red_line_df"
    ],
    "placeholders": [
      "logymd",
      "metric",
      "config_type",
      "config_id",
      "zone"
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
        "variableName": "metric"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "config_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "config_id"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zone"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300106",
    "ds_schema": "ba",
    "set_name": "底层基础概览-关联指标分析-增量下载完成率新老用户SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as user_type_arr,[\", user_storage_download_complete_cnt, \",array_sum(user_storage_download_complete_cnt)] as user_storage_download_complete_cnt,[\", user_download_login_cnt, \",array_sum(user_download_login_cnt)] as user_download_login_cnt\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"user_storage_download_complete_cnt[\" , config_id, \"]\")) as user_storage_download_complete_cnt, group_concat(concat(\"user_download_login_cnt[\" , config_id, \"]\")) as user_download_login_cnt from test.dim_gamebi_special_config where config_type = 'user_type') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300107",
    "ds_schema": "ba",
    "set_name": "底层基础概览-维度下钻-卡顿满足率机型数据集",
    "set_type": "sql",
    "set_sql": "select logymd, model_type, carden_battle_cnt_total, t1.carden_caton_cnt, t1.carden_battle_cnt from( select logymd, array_sum(carden_battle_cnt) as carden_battle_cnt_total, ${qffm_model_type_x} from test.ads_decismart_performance_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${zone}) res, unnest(model_type_arr, carden_caton_cnt, carden_battle_cnt) as t1(model_type, carden_caton_cnt, carden_battle_cnt) where ${model_type} ",
    "wide_table": "test.ads_decismart_performance_cube_di",
    "fact_tables": [
      "test.ads_decismart_performance_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_performance_cube_di"
    ],
    "placeholders": [
      "qffm_model_type_x",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone",
      "model_type"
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
        "variableName": "zone"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "model_type"
      },
      {
        "values": [
          "300108"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_model_type_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300108",
    "ds_schema": "ba",
    "set_name": "底层基础概览-关联指标分析-机型SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as model_type_arr,[\", carden_caton_cnt, \",array_sum(carden_caton_cnt)] as carden_caton_cnt,[\", carden_battle_cnt, \",array_sum(carden_battle_cnt)] as carden_battle_cnt\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"carden_caton_cnt[\" , config_id, \"]\")) as carden_caton_cnt, group_concat(concat(\"carden_battle_cnt[\" , config_id, \"]\")) as carden_battle_cnt from test.dim_gamebi_special_config where config_type = 'model_type') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300109",
    "ds_schema": "ba",
    "set_name": "实时概览-趋势图-ARPU",
    "set_type": "sql",
    "set_sql": "WITH t_dau_view AS( SELECT logymd, point, SUM(point_cnt) AS dau_point_cnt, SUM(day_cnt) AS dau_day_cnt FROM mt_ads_realtime.realtime_login a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY logymd, point ), t_charge_view AS ( SELECT logymd, point, SUM(point_amt) AS charge_point_amt, SUM(day_amt) AS charge_day_amt FROM mt_ads_realtime.realtime_charge a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY logymd, point ), t_charge_cnt_view AS ( SELECT logymd, point, SUM(point_cnt) AS charge_point_cnt, SUM(day_cnt) AS charge_day_cnt FROM mt_ads_realtime.realtime_charge_cnt a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY logymd, point ) SELECT COALESCE(charge.logymd,dau.logymd,charge_cnt.logymd) as logymd, COALESCE(charge.point,dau.point,charge_cnt.point) as point, charge_point_amt, dau_point_cnt, charge_point_cnt, charge_day_amt, dau_day_cnt, charge_day_cnt FROM t_charge_view charge FULL JOIN t_dau_view dau ON charge.logymd = dau.logymd AND charge.point = dau.point FULL JOIN t_charge_cnt_view charge_cnt ON charge.logymd = charge_cnt.logymd AND charge.point = charge_cnt.point ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_charge_cnt"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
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
    "dataset_id": "300110",
    "ds_schema": "ba",
    "set_name": "实时概览-指标汇总-ARPU",
    "set_type": "sql",
    "set_sql": "%{ #dims.isEmpty() ? 'with t_dau_view as( select point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point), t_charge_view as( select point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point) select charge_day_amt, dau_day_cnt from ( select charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.point = dau.point) tt1 where rnk = 1 ' : (#dims.size() == 1 && #dims.contains('region') ? 'with t_dau_view as( select region, point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, point), t_charge_view as( select region, point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, point) select region, charge_day_amt, dau_day_cnt from ( select dau.region, charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.region = dau.region and charge.point = dau.point) tt1 where rnk = 1' : 'with t_dau_view as( select region, country, point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, country, point), t_charge_view as( select region, country, point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, country, point) select region, country, charge_day_amt, dau_day_cnt from ( select dau.region, dau.country, charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.region = dau.region and charge.country = dau.country and charge.point = dau.point) tt1 where rnk = 1')}",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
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
    "dataset_id": "300111",
    "ds_schema": "ba",
    "set_name": "赛季维度配置表",
    "set_type": "sql",
    "set_sql": "select season_id,seanson_name,left(season_starttime,10) as season_starttime from test.dim_gamebi_season_config where season_starttime < curdate() and season_id > 22",
    "wide_table": "test.dim_gamebi_season_config",
    "fact_tables": [
      "test.dim_gamebi_season_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_season_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300112",
    "ds_schema": "ba",
    "set_name": "体验概览-指标卡-战场满意度",
    "set_type": "sql",
    "set_sql": "%{\"season\".equals(#dateType) ? \"select meas_value from( select *, ROW_NUMBER() OVER ( ORDER BY logymd DESC) AS rnum from ( select logymd, appname, date_type, data_type, meas_value from ( select logymd as data_range, appname, date_type, data_type, meas_value from test.ads_decismart_battle_satisfaction_degree a where dt = ( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${appname} and ${date_type} and ${country} and data_type = '#{data_type}') a left outer join( select season_id, seanson_name, left(season_starttime, 10) as logymd from test.dim_gamebi_season_config) b on a.data_range = b.season_id where ${logymd}) t1) rkk where rnum = 1\" : \"select meas_value from( select *, ROW_NUMBER() OVER ( ORDER BY logymd DESC) AS rnk from test.ads_decismart_battle_satisfaction_degree where dt = ( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${logymd} and ${appname} and ${date_type} and ${country} and data_type = '#{data_type}') rkk where rnk = 1\"}",
    "wide_table": "test.ads_decismart_battle_satisfaction_degree",
    "fact_tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_gamebi_season_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_gamebi_season_config"
    ],
    "placeholders": [
      "appname",
      "date_type",
      "country",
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
      "definition_type",
      "region"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300113",
    "ds_schema": "ba",
    "set_name": "体验概览-趋势图-战场满意度",
    "set_type": "sql",
    "set_sql": "%{\"season\".equals(#dateType) ? \"select data_range as logymd, meas_value from( select logymd as data_range, appname, country, date_type, data_type, meas_value from test.ads_decismart_battle_satisfaction_degree a where dt = ( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${appname} and ${date_type} and data_type = '#{data_type}') a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code left outer join( select season_id, seanson_name, left(season_starttime, 10) as logymd from test.dim_gamebi_season_config) c on a.data_range = c.season_id where ${logymd} and ${country}\" : \"select logymd, meas_value from test.ads_decismart_battle_satisfaction_degree a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${logymd} and ${appname} and ${date_type} and ${country} and data_type = '#{data_type}'\"}",
    "wide_table": "test.ads_decismart_battle_satisfaction_degree",
    "fact_tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_country_new",
      "test.dim_gamebi_season_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_country_new",
      "test.dim_gamebi_season_config"
    ],
    "placeholders": [
      "appname",
      "date_type",
      "definition_type",
      "logymd",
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
      "region"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300114",
    "ds_schema": "ba",
    "set_name": "体验概览-关联下钻-战场满意度国家区域",
    "set_type": "sql",
    "set_sql": "%{\"season\".equals(#dateType) ? \"select country, meas_value from( select country, meas_value, RANK() OVER ( ORDER BY logymd DESC) AS rnk from ( select logymd, appname, country, meas_value from ( select logymd as data_range, country, appname, meas_value from test.ads_decismart_battle_satisfaction_degree a where dt = ( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${appname} and ${date_type} and data_type = 'country') a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code left outer join ( select season_id, seanson_name, left(season_starttime, 10) as logymd from test.dim_gamebi_season_config ) c on a.data_range = c.season_id where ${logymd} and ${country} and ${region}) t1) rkk where rnk = 1\" : \" select country, meas_value from( select country, meas_value, RANK() OVER (ORDER BY logymd DESC) AS rnk from test.ads_decismart_battle_satisfaction_degree a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where dt = ( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${logymd} and ${appname} and ${date_type} and ${country} and ${region} and data_type = 'country') rkk where rnk = 1\"}",
    "wide_table": "test.ads_decismart_battle_satisfaction_degree",
    "fact_tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_country_new",
      "test.dim_gamebi_season_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_country_new",
      "test.dim_gamebi_season_config"
    ],
    "placeholders": [
      "appname",
      "date_type",
      "definition_type",
      "logymd",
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
    "dataset_id": "300115",
    "ds_schema": "ba",
    "set_name": "体验概览-关联下钻-战场满意度模块",
    "set_type": "sql",
    "set_sql": "%{\"season\".equals(#dateType) ? \"select meas_name, meas_value from( select meas_name, meas_value, RANK() OVER ( ORDER BY logymd DESC) AS rnk from ( select logymd, appname, meas_name, meas_value from ( select logymd as data_range, country, appname, meas_name, meas_value from test.ads_decismart_battle_satisfaction_degree a where dt = ( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${appname} and ${date_type} and data_type = 'model_type') a left outer join ( select season_id, seanson_name, left(season_starttime, 10) as logymd from test.dim_gamebi_season_config) b on a.data_range = b.season_id where ${logymd} ) t1) rkk where rnk = 1\" : \"select meas_name, meas_value from( select meas_name, meas_value, RANK() OVER ( ORDER BY logymd DESC) AS rnk from ( select logymd, country, appname, meas_name, meas_value from test.ads_decismart_battle_satisfaction_degree a where dt = ( select max(dt) from test.ads_decismart_battle_satisfaction_degree) and ${logymd} and ${appname} and ${date_type} and data_type = 'model_type') t1) rkk where rnk = 1\"}",
    "wide_table": "test.ads_decismart_battle_satisfaction_degree",
    "fact_tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_gamebi_season_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_battle_satisfaction_degree",
      "test.dim_gamebi_season_config"
    ],
    "placeholders": [
      "appname",
      "date_type",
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
      "country",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300116",
    "ds_schema": "ba",
    "set_name": "体验概览-段位&活跃相关按天分组",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(online_dur) as online_dur, sum(battle_cnt) as battle_cnt, sum(active_cnt) as active_cnt, sum(reach_his_bigrank_role_cnt) as reach_his_bigrank_role_cnt, sum(his_rank_role_cnt) as his_rank_role_cnt, sum(reach_last_season_bigrank_cnt) as reach_last_season_bigrank_cnt, sum(last_season_rank_role_cnt) as last_season_rank_role_cnt from test.ads_decismart_rank_analysis a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region} group by date_range",
    "wide_table": "test.ads_decismart_rank_analysis",
    "fact_tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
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
    "dataset_id": "300117",
    "ds_schema": "ba",
    "set_name": "体验概览-段位&活跃相关指标表",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, online_dur, battle_cnt, active_cnt, reach_his_bigrank_role_cnt, his_rank_role_cnt, reach_last_season_bigrank_cnt, last_season_rank_role_cnt from test.ads_decismart_rank_analysis a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}",
    "wide_table": "test.ads_decismart_rank_analysis",
    "fact_tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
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
        "variableName": "ol_dur_user_type"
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
      "ol_dur_user_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300118",
    "ds_schema": "ba",
    "set_name": "体验概览-人均在线时长维度下转-用户类型",
    "set_type": "sql",
    "set_sql": "select logymd, ol_dur_user_type, ol_dur_user_type_role_cnt_arr_total, t1.ol_dur_user_type_arr, t1.ol_dur_user_type_role_cnt_arr from( select date_range as logymd, array_sum(ol_dur_user_type_role_cnt_arr) as ol_dur_user_type_role_cnt_arr_total, ${qffm_ol_dur_user_type_x} from test.ads_decismart_rank_analysis a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(ol_dur_user_type_array, ol_dur_user_type_arr, ol_dur_user_type_role_cnt_arr) as t1(ol_dur_user_type, ol_dur_user_type_arr, ol_dur_user_type_role_cnt_arr) where ${ol_dur_user_type}",
    "wide_table": "test.ads_decismart_rank_analysis",
    "fact_tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_ol_dur_user_type_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "ol_dur_user_type"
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
        "values": [
          "300119"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_ol_dur_user_type_x"
      }
    ],
    "unmatched_placeholders": [
      "ol_dur_user_type"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300119",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-人均在线时长用户类型SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as ol_dur_user_type_array,[\", ol_dur_user_type_arr, \",online_dur] as ol_dur_user_type_arr,[\", ol_dur_user_type_role_cnt_arr, \",active_cnt] as ol_dur_user_type_role_cnt_arr\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"ol_dur_user_type_arr[\" , config_id, \"]\")) as ol_dur_user_type_arr, group_concat(concat(\"ol_dur_user_type_role_cnt_arr[\" , config_id, \"]\")) as ol_dur_user_type_role_cnt_arr from test.dim_gamebi_special_config where config_type = 'ol_dur_user_type') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300120",
    "ds_schema": "ba",
    "set_name": "体验概览-人均在线时长社会属性-年龄",
    "set_type": "sql",
    "set_sql": "select logymd, age_group, ol_dur_age_group_role_cnt_arr_total, t1.ol_dur_age_group_arr, t1.ol_dur_age_group_role_cnt_arr from( select date_range as logymd, array_sum(ol_dur_age_group_role_cnt_arr) as ol_dur_age_group_role_cnt_arr_total, ${qffm_age_group_x} from test.ads_decismart_rank_analysis a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(age_group_arr, ol_dur_age_group_arr, ol_dur_age_group_role_cnt_arr) as t1(age_group, ol_dur_age_group_arr, ol_dur_age_group_role_cnt_arr) where ${age_group}",
    "wide_table": "test.ads_decismart_rank_analysis",
    "fact_tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_age_group_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "age_group"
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
        "variableName": "age_group"
      },
      {
        "values": [
          "300121"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_age_group_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300121",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-人均在线时长社会属性年龄SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as age_group_arr,[\", ol_dur_age_group_arr, \",array_sum(ol_dur_age_group_arr)] as ol_dur_age_group_arr,[\", ol_dur_age_group_role_cnt_arr, \",array_sum(ol_dur_age_group_role_cnt_arr)] as ol_dur_age_group_role_cnt_arr\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"ol_dur_age_group_arr[\" , config_id, \"]\")) as ol_dur_age_group_arr, group_concat(concat(\"ol_dur_age_group_role_cnt_arr[\" , config_id, \"]\")) as ol_dur_age_group_role_cnt_arr from test.dim_gamebi_special_config where config_type = 'age_group') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300122",
    "ds_schema": "ba",
    "set_name": "体验概览-人均在线时长社会属性-性别",
    "set_type": "sql",
    "set_sql": "select logymd, sex, ol_dur_sex_role_cnt_arr_total, t1.ol_dur_sex_arr, t1.ol_dur_sex_role_cnt_arr from( select date_range as logymd, array_sum(ol_dur_sex_role_cnt_arr) as ol_dur_sex_role_cnt_arr_total, ${qffm_sex_x} from test.ads_decismart_rank_analysis a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(sex_arr, ol_dur_sex_arr, ol_dur_sex_role_cnt_arr) as t1(sex, ol_dur_sex_arr, ol_dur_sex_role_cnt_arr) where ${sex}",
    "wide_table": "test.ads_decismart_rank_analysis",
    "fact_tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_sex_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "sex"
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
        "variableName": "sex"
      },
      {
        "values": [
          "300123"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_sex_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300123",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-人均在线时长社会属性性别SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as sex_arr,[\", ol_dur_sex_arr, \",array_sum(ol_dur_sex_arr)] as ol_dur_sex_arr,[\", ol_dur_sex_role_cnt_arr, \",array_sum(ol_dur_sex_role_cnt_arr)] as ol_dur_sex_role_cnt_arr\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"ol_dur_sex_arr[\" , config_id, \"]\")) as ol_dur_sex_arr, group_concat(concat(\"ol_dur_sex_role_cnt_arr[\" , config_id, \"]\")) as ol_dur_sex_role_cnt_arr from test.dim_gamebi_special_config where config_type = 'sex') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300124",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标-玩家段位分布",
    "set_type": "sql",
    "set_sql": "select logymd, day_last_bigranklvl, active_cnt, t1.rank_distribute_role_array from( select date_range as logymd, active_cnt, ${qffm_day_last_bigranklvl_x} from test.ads_decismart_rank_analysis a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(day_last_bigranklvl_arr, rank_distribute_role_array) as t1(day_last_bigranklvl, rank_distribute_role_array)",
    "wide_table": "test.ads_decismart_rank_analysis",
    "fact_tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_rank_analysis",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_day_last_bigranklvl_x",
      "definition_type",
      "logymd",
      "appname",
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
        "values": [
          "300125"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_day_last_bigranklvl_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300125",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标-玩家段位分布SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \"] as day_last_bigranklvl_arr,[\", rank_distribute_role_array, \"] as rank_distribute_role_array\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"rank_distribute_role_array[\" , config_id+1, \"]\")) as rank_distribute_role_array from test.dim_gamebi_special_config where config_type = 'day_last_bigranklvl') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300126",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标转化漏斗tab-新增玩家",
    "set_type": "sql",
    "set_sql": "select logymd, new_user_battle_funnel, t1.new_user_battle_cnt, t1.new_user_battle_cnt_pre, CAST(t1.config_order AS INT) AS config_order from( select logymd, ${qffm_new_user_battle_funnel_x} from test.ads_decismart_new_recall_battle_funnel a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(new_user_battle_funnel_arr, config_order_arr, new_user_battle_cnt_array, new_user_battle_cnt_pre_array) as t1(new_user_battle_funnel, config_order, new_user_battle_cnt, new_user_battle_cnt_pre) where new_user_battle_funnel != 'unused' and ${new_user_battle_funnel}",
    "wide_table": "test.ads_decismart_new_recall_battle_funnel",
    "fact_tables": [
      "test.ads_decismart_new_recall_battle_funnel",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_new_recall_battle_funnel",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_new_user_battle_funnel_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "new_user_battle_funnel"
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
        "variableName": "new_user_battle_funnel"
      },
      {
        "values": [
          "300127"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_new_user_battle_funnel_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300127",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标转化漏斗tab-新增玩家SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'unused'] as new_user_battle_funnel_arr,[\", config_order ,\", 'unused'] as config_order_arr,[\", new_user_battle_cnt_array, \", -999] as new_user_battle_cnt_array,[new_user_cnt,\", new_user_battle_cnt_pre_array, \"] as new_user_battle_cnt_pre_array\") from( select group_concat(concat(\"'\", config_id), \"'\" order by config_order) as config_id, group_concat(concat(\"'\", config_order), \"'\" order by config_order) as config_order, group_concat(concat(\"new_user_battle_cnt_array[\" , config_order, \"]\") order by config_order) as new_user_battle_cnt_array, group_concat(concat(\"new_user_battle_cnt_array[\" , config_order, \"]\") order by config_order) as new_user_battle_cnt_pre_array from test.dim_gamebi_special_config where config_type = 'new_user_battle_funnel') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300128",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标转化漏斗tab-回流玩家",
    "set_type": "sql",
    "set_sql": "select logymd, recall_user_battle_funnel, t1.recall_user_battle_cnt, t1.recall_user_battle_cnt_pre, CAST(t1.config_order AS INT) AS config_order from( select logymd, ${qffm_recall_user_battle_funnel_x} from test.ads_decismart_new_recall_battle_funnel a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(recall_user_battle_funnel_arr, config_order_arr, recall_user_battle_cnt_array, recall_user_battle_cnt_pre_array) as t1(recall_user_battle_funnel, config_order, recall_user_battle_cnt, recall_user_battle_cnt_pre) where recall_user_battle_funnel != 'unused' and ${recall_user_battle_funnel}",
    "wide_table": "test.ads_decismart_new_recall_battle_funnel",
    "fact_tables": [
      "test.ads_decismart_new_recall_battle_funnel",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_new_recall_battle_funnel",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_recall_user_battle_funnel_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "recall_user_battle_funnel"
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
        "variableName": "recall_user_battle_funnel"
      },
      {
        "values": [
          "300129"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_recall_user_battle_funnel_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300129",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标转化漏斗tab-回流玩家SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'unused'] as recall_user_battle_funnel_arr,[\", config_order ,\", 'unused'] as config_order_arr,[\", recall_user_battle_cnt_array, \", -999] as recall_user_battle_cnt_array,[recall_user_cnt,\", recall_user_battle_cnt_pre_array, \"] as recall_user_battle_cnt_pre_array\") from( select group_concat(concat(\"'\", config_id), \"'\" order by config_order) as config_id, group_concat(concat(\"'\", config_order), \"'\" order by config_order) as config_order, group_concat(concat(\"recall_user_battle_cnt_array[\" , config_order, \"]\") order by config_order) as recall_user_battle_cnt_array, group_concat(concat(\"recall_user_battle_cnt_array[\" , config_order, \"]\") order by config_order) as recall_user_battle_cnt_pre_array from test.dim_gamebi_special_config where config_type = 'recall_user_battle_funnel') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300130",
    "ds_schema": "ba",
    "set_name": "体验概览-指标卡趋势图指标汇总",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, day_black_cnt_country_fz, day_battle_cnt_country_fm, day_battle_black_num_country_fz, day_battle_num_country_fm, array_sum(match_exp_matchid_socre_array) as match_exp_matchid_socre_array, array_sum(match_exp_match_num_array) as match_exp_match_num_array, myth_user_cnt_fz, myth_user_cnt_total_fm, battle_success_fz, match_success_fm, battle_warmcnt_fz, total_battle_cnt_warm_fm, not_dominating_cnt_fz, leading_game_cnt_fm, battle_report_abuse_cnt, battle_report_violation_cnt, battle_complaint_abuse_succ_cnt, battle_complaint_total_cnt, battle_complaint_violation_cnt, battle_judge_abuse_succ_cnt, battle_judge_violation_succ_cnt, battle_report_cnt, day_battle_dur_fz, day_battle_dur_cnt_fm, day_battle_cnt_surr_fm from mt_ads.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region} and ${big_ranklevel}",
    "wide_table": "mt_ads.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "mt_ads.ads_decismart_country_social_battle_exp_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_country_social_battle_exp_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "big_ranklevel"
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
        "variableName": "big_ranklevel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300131",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-开黑率排位类型",
    "set_type": "sql",
    "set_sql": "select logymd, black_battle_type, day_battle_cnt_total, day_black_type_cnt_total, t1.day_black_type_cnt from( select date_range as logymd, day_battle_cnt_country_fm as day_battle_cnt_total, array_sum(day_black_type_cnt_array) as day_black_type_cnt_total, ${qffm_black_battle_type_x} from test.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(black_battle_type_arr, day_black_type_cnt_array) as t1(black_battle_type, day_black_type_cnt) where ${black_battle_type}",
    "wide_table": "test.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_black_battle_type_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "black_battle_type"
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
        "variableName": "black_battle_type"
      },
      {
        "values": [
          "300132"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_black_battle_type_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300132",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-开黑率排位类型 SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as black_battle_type_arr,[\", day_black_type_cnt_array, \",array_sum(day_black_type_cnt_array)] as day_black_type_cnt_array\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"day_black_type_cnt_array[\" , config_order, \"]\")) as day_black_type_cnt_array from test.dim_gamebi_special_config where config_type = 'black_battle_type') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300133",
    "ds_schema": "ba",
    "set_name": "体验概览-开黑率社会属性-年龄",
    "set_type": "sql",
    "set_sql": "select logymd, age_group, day_black_cnt_age_total, t1.day_black_cnt_age, t1.day_battle_cnt_age from( select date_range as logymd, array_sum(day_black_cnt_age_array) as day_black_cnt_age_total, ${qffm_age_group_x} from test.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(age_group_arr, day_black_cnt_age_array, day_battle_cnt_age_array) as t1(age_group, day_black_cnt_age, day_battle_cnt_age) where ${age_group} and day_black_cnt_age is not null and day_battle_cnt_age is not null",
    "wide_table": "test.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_age_group_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "age_group"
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
        "variableName": "age_group"
      },
      {
        "values": [
          "300134"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_age_group_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300134",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-开黑率社会属性年龄SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as age_group_arr,[\", day_black_cnt_age_array, \",array_sum(day_black_cnt_age_array)] as day_black_cnt_age_array,[\", day_battle_cnt_age_array, \",array_sum(day_battle_cnt_age_array)] as day_battle_cnt_age_array\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"day_black_cnt_age_array[\" , config_order, \"]\")) as day_black_cnt_age_array, group_concat(concat(\"day_battle_cnt_age_array[\" , config_order, \"]\")) as day_battle_cnt_age_array from test.dim_gamebi_special_config where config_type = 'age_group') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300135",
    "ds_schema": "ba",
    "set_name": "体验概览-开黑率社会属性-性别",
    "set_type": "sql",
    "set_sql": "select logymd, sex, day_black_cnt_sex_total, t1.day_black_cnt_sex, t1.day_battle_cnt_sex from( select date_range as logymd, array_sum(day_black_cnt_sex_array) as day_black_cnt_sex_total, ${qffm_sex_x} from test.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(sex_arr, day_black_cnt_sex_array, day_battle_cnt_sex_array) as t1(sex, day_black_cnt_sex, day_battle_cnt_sex) where ${sex} and day_black_cnt_sex is not null and day_battle_cnt_sex is not null",
    "wide_table": "test.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_sex_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "sex"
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
        "variableName": "sex"
      },
      {
        "values": [
          "300136"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_sex_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300136",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-开黑率社会属性性别SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as sex_arr,[\", day_black_cnt_sex_array, \",array_sum(day_black_cnt_sex_array)] as day_black_cnt_sex_array,[\", day_battle_cnt_sex_array, \",array_sum(day_battle_cnt_sex_array)] as day_battle_cnt_sex_array\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"day_black_cnt_sex_array[\" , config_order, \"]\")) as day_black_cnt_sex_array, group_concat(concat(\"day_battle_cnt_sex_array[\" , config_order, \"]\")) as day_battle_cnt_sex_array from test.dim_gamebi_special_config where config_type = 'sex') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300137",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-服务器匹配体验平均分",
    "set_type": "sql",
    "set_sql": "select logymd, matchid, match_exp_match_num_total, t1.match_exp_matchid_socre, t1.match_exp_match_num from( select date_range as logymd, array_sum(match_exp_match_num_array) as match_exp_match_num_total, ${qffm_matchid_x} from test.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region}) res, unnest(matchid_arr, match_exp_matchid_socre_array, match_exp_match_num_array) as t1(matchid, match_exp_matchid_socre, match_exp_match_num) where ${matchid}",
    "wide_table": "test.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_matchid_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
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
        "variableName": "matchid"
      },
      {
        "values": [
          "300138"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_matchid_x"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300138",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-服务器匹配体验平均分SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", config_id, \",'total'] as matchid_arr,[\", match_exp_matchid_socre_array, \",array_sum(match_exp_matchid_socre_array)] as match_exp_matchid_socre_array,[\", match_exp_match_num_array, \",array_sum(match_exp_match_num_array)] as match_exp_match_num_array\") from( select group_concat(concat(\"'\", config_id), \"'\") as config_id, group_concat(concat(\"match_exp_matchid_socre_array[\" , config_order, \"]\")) as match_exp_matchid_socre_array, group_concat(concat(\"match_exp_match_num_array[\" , config_order, \"]\")) as match_exp_match_num_array from test.dim_gamebi_special_config where config_type = 'matchid') tempView",
    "wide_table": "test.dim_gamebi_special_config",
    "fact_tables": [
      "test.dim_gamebi_special_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_special_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300139",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-段位匹配体验平均分",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, big_ranklevel, array_sum(match_exp_matchid_socre_array) as match_exp_matchid_socre, array_sum(match_exp_match_num_array) as match_exp_match_num from test.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region} and ${big_ranklevel} and big_ranklevel != -99999",
    "wide_table": "test.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "big_ranklevel"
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
        "variableName": "big_ranklevel"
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
    "dataset_id": "300140",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, day_battle_dur_fz, day_battle_dur_cnt_fm, day_invaild_battle_cnt_fz, day_invaild_battle_cnt_fm, day_battle_cnt_surr_fz, day_battle_cnt_surr_fm, successcnt_match_time_fm, battlecnt_match_time_fm, totalmatchtime_match_time_fm, not_dominating_cnt_fz, leading_game_cnt_fm from mt_ads.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region} and ${pvptype} and ${realpvptype} and ${big_ranklevel}",
    "wide_table": "mt_ads.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "mt_ads.ads_decismart_country_social_battle_exp_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_country_social_battle_exp_di",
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
      "realpvptype",
      "big_ranklevel"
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
        "variableName": "realpvptype"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "big_ranklevel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300141",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-英雄出场率禁率胜率",
    "set_type": "sql",
    "set_sql": "select logymd, heroid, day_hero_app_cnt_total, day_hero_ban_cnt_total, day_hero_app_cnt, day_hero_ban_cnt, day_hero_win_cnt from( select date_range as logymd, array_sum(day_hero_app_cnt_array) as day_hero_app_cnt_total, array_sum(day_hero_ban_cnt_array) as day_hero_ban_cnt_total, ${qffm_heroid_x} from test.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and logymd >= '2024-01-01' and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region} and ${pvptype} and ${big_ranklevel}) res, unnest(heroid_arr, day_hero_app_cnt_array, day_hero_ban_cnt_array, day_hero_win_cnt_array) as t1(heroid, day_hero_app_cnt, day_hero_ban_cnt, day_hero_win_cnt) where ${heroid}",
    "wide_table": "test.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "qffm_heroid_x",
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "pvptype",
      "big_ranklevel",
      "heroid"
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
        "variableName": "big_ranklevel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "hero"
      },
      {
        "values": [
          "300142"
        ],
        "operator": null,
        "valueBind": "qffm",
        "variableName": "qffm_heroid_x"
      }
    ],
    "unmatched_placeholders": [
      "heroid"
    ],
    "unused_variables": [
      "hero"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300142",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-英雄出场率禁率胜率SQLTemplate",
    "set_type": "sql",
    "set_sql": "select concat(\"[\", heroid, \",'total'] as heroid_arr,[\", day_hero_app_cnt_array, \",array_sum(day_hero_app_cnt_array)] as day_hero_app_cnt_array,[\", day_hero_ban_cnt_array, \",array_sum(day_hero_ban_cnt_array)] as day_hero_ban_cnt_array,[\", day_hero_win_cnt_array, \",array_sum(day_hero_win_cnt_array)] as day_hero_win_cnt_array\") from( select group_concat(concat(\"'\", heroid), \"'\") as heroid, group_concat(concat(\"day_hero_app_cnt_array[\" , hero_order, \"]\")) as day_hero_app_cnt_array, group_concat(concat(\"day_hero_ban_cnt_array[\" , hero_order, \"]\")) as day_hero_ban_cnt_array, group_concat(concat(\"day_hero_win_cnt_array[\" , hero_order, \"]\")) as day_hero_win_cnt_array from test.dim_gamebi_hero_config) tempView",
    "wide_table": "test.dim_gamebi_hero_config",
    "fact_tables": [
      "test.dim_gamebi_hero_config"
    ],
    "dim_tables": [],
    "tables": [
      "test.dim_gamebi_hero_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300143",
    "ds_schema": "ba",
    "set_name": "体验概览-二级指标数据集-对局时长",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, day_battle_dur_fz, day_battle_dur_cnt_fm, if(big_ranklevel = 0, day_battle_dur_fz, null) as day_battle_dur_fz_0, if(big_ranklevel = 1, day_battle_dur_fz, null) as day_battle_dur_fz_1, if(big_ranklevel = 2, day_battle_dur_fz, null) as day_battle_dur_fz_2, if(big_ranklevel = 3, day_battle_dur_fz, null) as day_battle_dur_fz_3, if(big_ranklevel = 4, day_battle_dur_fz, null) as day_battle_dur_fz_4, if(big_ranklevel = 5, day_battle_dur_fz, null) as day_battle_dur_fz_5, if(big_ranklevel = 6, day_battle_dur_fz, null) as day_battle_dur_fz_6, if(big_ranklevel = 7, day_battle_dur_fz, null) as day_battle_dur_fz_7, if(big_ranklevel = 0, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_0, if(big_ranklevel = 1, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_1, if(big_ranklevel = 2, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_2, if(big_ranklevel = 3, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_3, if(big_ranklevel = 4, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_4, if(big_ranklevel = 5, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_5, if(big_ranklevel = 6, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_6, if(big_ranklevel = 7, day_battle_dur_cnt_fm, null) as day_battle_dur_cnt_fm_7 from test.ads_decismart_country_social_battle_exp_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region} and ${pvptype} and ${realpvptype}",
    "wide_table": "test.ads_decismart_country_social_battle_exp_di",
    "fact_tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "test.ads_decismart_country_social_battle_exp_di",
      "test.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "date_type",
      "country",
      "region",
      "pvptype",
      "realpvptype"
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
        "variableName": "realpvptype"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "big_ranklevel"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "big_ranklevel"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300144",
    "ds_schema": "ba",
    "set_name": "实时指标卡zgame——活跃",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, network , max(day_cnt) AS day_cnt FROM mt_ads_realtime.realtime_login a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} and ${appname}) b ON a.country = b.country_code WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) GROUP BY logymd, region, country, network",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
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
    "dataset_id": "300145",
    "ds_schema": "ba",
    "set_name": "实时指标卡zgame——收入",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_amt) as day_amt from( select granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt from mt_ads_realtime.realtime_charge) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300146",
    "ds_schema": "ba",
    "set_name": "实时指标卡zgame——新增",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_create_role) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300147",
    "ds_schema": "ba",
    "set_name": "实时趋势图zgame——活跃",
    "set_type": "sql",
    "set_sql": "select logymd, point, country, region, sum(point_cnt) as point_cnt, sum(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_login) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point, country, region",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300148",
    "ds_schema": "ba",
    "set_name": "实时指标卡zgame——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT point, SUM(online_num) AS online_num, SUM(online_num) AS pcu, SUM(SUM(online_num)) OVER () / (MAX(point) OVER() + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_zgame WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY point\n",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_zgame",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame"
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
    "dataset_id": "300149",
    "ds_schema": "ba",
    "set_name": " 实时趋势图zgame——收入",
    "set_type": "sql",
    "set_sql": "select logymd, point, country, region , sum(point_amt) as point_amt, sum(day_amt) as day_amt from( select granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt from mt_ads_realtime.realtime_charge) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point, country, region",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300150",
    "ds_schema": "ba",
    "set_name": "实时趋势图zgame——新增",
    "set_type": "sql",
    "set_sql": " select logymd, point, country, region, sum(point_cnt) as point_cnt, sum(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_create_role) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point, country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300151",
    "ds_schema": "ba",
    "set_name": "实时趋势图zgame——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, CASE WHEN point = MAX(point) OVER( PARTITION BY logymd ) AND SUM(online_num) = 0 THEN NULL ELSE SUM(online_num) END AS online_num, MAX(pcu) AS pcu, avg(acu) AS acu FROM ( WITH t AS( SELECT logymd, point, country, region, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_zgame WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point ), t_pcu AS ( SELECT logymd, point, SUM(online_num) AS online_num, MAX(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS pcu, AVG(SUM(online_num)) OVER ( PARTITION BY logymd ORDER BY point ) AS acu FROM t GROUP BY logymd, point ), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point ) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu, online_num_acu / (point + 1) AS acu FROM ( SELECT *, MAX(pcu) OVER ( PARTITION BY logymd ORDER BY point ) AS max_pcu, SUM(online_num) OVER ( PARTITION BY logymd ORDER BY point ) AS online_num_acu FROM ( SELECT MAX(COALESCE(t_pcu.logymd, t_incr.logymd)) AS logymd, MAX(COALESCE(t_pcu.point, t_incr.point)) AS point, MAX(COALESCE(t_pcu.online_num, NULL)) AS online_num, MAX(COALESCE(t_pcu.pcu, NULL)) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point GROUP BY t_pcu.point ) t ) t ) SELECT logymd, point, online_num, pcu, acu FROM t_all WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) ORDER BY logymd, point ) AS tmp GROUP BY logymd, point\n",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_zgame",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame"
    ],
    "dim_tables": [
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame",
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
    "dataset_id": "300152",
    "ds_schema": "ba",
    "set_name": "实时分区域数据zgame——活跃",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_login) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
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
    "dataset_id": "300153",
    "ds_schema": "ba",
    "set_name": "实时分国家数据zgame——活跃",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_cnt) as day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "pushdown_dims",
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
      "pushdown_dims",
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300154",
    "ds_schema": "ba",
    "set_name": "实时概览zgame-趋势图-ARPU",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select logymd, point, sum(point_cnt) as dau_point_cnt, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point), t_charge_view as( select logymd, point, sum(point_amt) as charge_point_amt, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point) select if(charge.logymd is null, dau.logymd, charge.logymd) as logymd, if(charge.point is null, dau.point, charge.point) as point, charge_point_amt, dau_point_cnt, charge_day_amt, dau_day_cnt from t_charge_view charge full join t_dau_view dau on charge.logymd = dau.logymd and charge.point = dau.point ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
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
    "dataset_id": "300155",
    "ds_schema": "ba",
    "set_name": "实时分区域数据zgame——收入",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_amt) as day_amt from( select granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt from mt_ads_realtime.realtime_charge) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region ",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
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
    "dataset_id": "300156",
    "ds_schema": "ba",
    "set_name": "实时分国家数据zgame——收入",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_amt) as day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims} ",
    "wide_table": "mt_ads_realtime.realtime_charge",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "pushdown_dims",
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
      "pushdown_dims",
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300157",
    "ds_schema": "ba",
    "set_name": "实时分区域数据zgame——新增",
    "set_type": "sql",
    "set_sql": "select country, region, max(day_cnt) as day_cnt from( select granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt from mt_ads_realtime.realtime_create_role) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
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
    "dataset_id": "300158",
    "ds_schema": "ba",
    "set_name": "实时分国家数据zgame—新增",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_cnt) as day_cnt from mt_ads_realtime.realtime_create_role a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_create_role",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "pushdown_dims",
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
      "pushdown_dims",
      "IS_USE_CURRENT_POINT"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300159",
    "ds_schema": "ba",
    "set_name": "实时分区域数据zgame——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT region, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM ( SELECT region, point, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_zgame WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY region, point ) t GROUP BY region\n",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_zgame",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame"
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
    "dataset_id": "300160",
    "ds_schema": "ba",
    "set_name": "实时分国家数据zgame—pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT country, MAX(online_num) AS pcu, SUM(online_num) / (MAX(point) + 1) AS acu FROM ( SELECT country, point, SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_zgame WHERE point <= ( SELECT IF( ${IS_USE_CURRENT_POINT}, floor( ( hour(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country, point ) t GROUP BY country",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_zgame",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_zgame"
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
    "dataset_id": "300161",
    "ds_schema": "ba",
    "set_name": "离线RogerPrimary数据集合zgame",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${user_type} group by date_range",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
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
      "network_group",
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
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300162",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集zgame-分区域",
    "set_type": "sql",
    "set_sql": "select  logymd, region, country, pcu, acu from mt_ads.ads_gamebi_roger_primary_cube_di   where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${definition_type} and ${grouping_name} ",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di"
    ],
    "placeholders": [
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
        "valueBind": "qf_ignore",
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [
      "region",
      "grouping_name"
    ],
    "unused_variables": [
      "user_type"
    ],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300163",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集zgame-分区域",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${user_type} group by logymd, region",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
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
      "network_group",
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
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300164",
    "ds_schema": "ba",
    "set_name": "离线数据集指标卡zgame-分区域国家",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, a.country as country, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${user_type} group by logymd, region, country",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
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
      "network_group",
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
        "variableName": "user_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300165",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合zgame",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${user_type} group by date_range ${pushdown_dims} ",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "pushdown_dims",
      "definition_type",
      "appname",
      "logymd",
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
    "dataset_id": "300166",
    "ds_schema": "ba",
    "set_name": "实时指标汇总zgame",
    "set_type": "sql",
    "set_sql": "SELECT CASE WHEN t1.region IS NOT NULL THEN t1.region WHEN t2.region IS NOT NULL THEN t2.region END AS region , CASE WHEN t1.country IS NOT NULL THEN t1.country WHEN t2.country IS NOT NULL THEN t2.country END AS country, t1.active_cnt, t1.create_role_cnt, t1.recurring_cnt, t1.charge_amt , t2.pcu, t2.acu FROM( SELECT country, region, max(active_cnt) AS active_cnt , max(create_role_cnt) AS create_role_cnt, max(recurring_cnt) AS recurring_cnt , max(charge_amt) AS charge_amt, 0 AS pcu, 0 AS acu FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, day_cnt AS active_cnt, 0 AS create_role_cnt, 0 AS recurring_cnt , 0 AS charge_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_login UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, network, 0 AS active_cnt, day_cnt AS create_role_cnt, 0 AS recurring_cnt , 0 AS charge_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_create_role UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, network, 0 AS active_cnt, 0 AS create_role_cnt, day_cnt AS recurring_cnt , 0 AS charge_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_recurring UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, network, 0 AS active_cnt, 0 AS create_role_cnt, 0 AS recurring_cnt , day_amt AS charge_amt, 0 AS pcu, 0 AS acu FROM mt_ads_realtime.realtime_charge) a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_zgame WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region ) t1 FULL JOIN ( SELECT country, region, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_zgame WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country, region ) t2 ON t1.country = t2.country AND t1.region = t2.region ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_online_cube_view_zgame"
    ],
    "dim_tables": [
      "mt_dim.dim_country_zgame"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_online_cube_view_zgame",
      "mt_dim.dim_country_zgame"
    ],
    "placeholders": [
      "definition_type",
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
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300167",
    "ds_schema": "ba",
    "set_name": "实时概览zgame-指标汇总-ARPU",
    "set_type": "sql",
    "set_sql": "%{ #dims.isEmpty() ? 'with t_dau_view as( select point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_zgame where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point), t_charge_view as( select point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_zgame where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point) select charge_day_amt, dau_day_cnt from ( select charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.point = dau.point ) tt1 where rnk = 1' : (#dims.size() == 1 && #dims.contains('region') ? 'with t_dau_view as( select region, point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_zgame where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, point), t_charge_view as( select region, point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_zgame where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, point) select region, charge_day_amt, dau_day_cnt from ( select dau.region, charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.region = dau.region and charge.point = dau.point ) tt1 where rnk = 1' : 'with t_dau_view as( select region, country, point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_zgame where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, country, point), t_charge_view as( select region, country, point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_zgame where ${definition_type} ) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by region, country, point) select region, country, charge_day_amt, dau_day_cnt from ( select dau.region, dau.country, charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.region = dau.region and charge.country = dau.country and charge.point = dau.point ) tt1 where rnk = 1 ')}",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_zgame"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_zgame"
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
    "dataset_id": "300168",
    "ds_schema": "ba",
    "set_name": "实时概览指标卡-新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} AND point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) GROUP BY logymd, region, country",
    "wide_table": "mt_ads_realtime.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_retention",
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
    "dataset_id": "300169",
    "ds_schema": "ba",
    "set_name": "实时趋势图——新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, country, region, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d, point FROM mt_ads_realtime_pre.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}",
    "wide_table": "mt_ads_realtime_pre.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention",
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
    "dataset_id": "300170",
    "ds_schema": "ba",
    "set_name": "实时分区域数据——新增留存",
    "set_type": "sql",
    "set_sql": "select country, region, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d from( select granularity_type, date_type, appname, logymd, point, country, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d from mt_ads_realtime_pre.realtime_create_role_retention) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region ",
    "wide_table": "mt_ads_realtime_pre.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime_pre.realtime_create_role_retention",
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
    "dataset_id": "300171",
    "ds_schema": "ba",
    "set_name": "实时指标汇总-包含留存",
    "set_type": "sql",
    "set_sql": "SELECT CASE WHEN t1.region IS NOT NULL THEN t1.region WHEN t2.region IS NOT NULL THEN t2.region END AS region , CASE WHEN t1.country IS NOT NULL THEN t1.country WHEN t2.country IS NOT NULL THEN t2.country END AS country, t1.active_cnt, t1.create_role_cnt, t1.recurring_cnt, t1.charge_amt , t1.create_role_day_cnt, t1.login_day_cnt, t1.create_role_day_cnt_7d, t1.login_day_cnt_7d, t2.pcu, t2.acu FROM( SELECT country, region, max(active_cnt) AS active_cnt , max(create_role_cnt) AS create_role_cnt, max(recurring_cnt) AS recurring_cnt , max(charge_amt) AS charge_amt, null AS pcu, null AS acu, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d, max(login_day_cnt_7d) AS login_day_cnt_7d FROM ( SELECT granularity_type, date_type, appname, logymd, point , country, day_cnt AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_login UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, day_cnt AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_create_role UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, day_cnt AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_recurring UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , day_amt AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_charge UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, create_role_day_cnt, login_day_cnt, create_role_day_cnt_7d, login_day_cnt_7d FROM mt_ads_realtime_pre.realtime_create_role_retention) a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region) t1 FULL JOIN ( SELECT country, region, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country, region) t2 ON t1.country = t2.country AND t1.region = t2.region",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime_pre.realtime_create_role_retention",
      "mt_ads_realtime.realtime_online_cube_view"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime_pre.realtime_create_role_retention",
      "mt_ads_realtime.realtime_online_cube_view",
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
    "dataset_id": "300172",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] AS register_cnt, IF(register_reten_cnt[1] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_1_total, IF(register_reten_cnt[2] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_2_total, IF(register_reten_cnt[3] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_3_total, IF(register_reten_cnt[7] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_7_total, IF(register_reten_cnt[14] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_14_total, IF(register_reten_cnt[30] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_30_total, register_reten_cnt[1] AS register_reten_cnt_1, register_reten_cnt[2] AS register_reten_cnt_2, register_reten_cnt[3] AS register_reten_cnt_3, register_reten_cnt[7] AS register_reten_cnt_7, register_reten_cnt[14] AS register_reten_cnt_14, register_reten_cnt[30] AS register_reten_cnt_30, IF(pure_reten_cnt[2] IS NULL, 0, pure_reten_cnt[1]) AS pure_reten_cnt_2_total, IF(pure_reten_cnt[7] IS NULL, 0, pure_reten_cnt[1]) AS pure_reten_cnt_7_total, IF(pure_reten_cnt[14] IS NULL, 0, pure_reten_cnt[1]) AS pure_reten_cnt_14_total, IF(pure_reten_cnt[30] IS NULL, 0, pure_reten_cnt[1]) AS pure_reten_cnt_30_total, pure_reten_cnt[2] AS pure_reten_cnt_2, pure_reten_cnt[7] AS pure_reten_cnt_7, pure_reten_cnt[14] AS pure_reten_cnt_14, pure_reten_cnt[30] AS pure_reten_cnt_30, register_charge_amt[1] AS register_charge_amt_1, register_charge_amt[2] AS register_charge_amt_2, register_charge_amt[3] AS register_charge_amt_3, register_charge_amt[4] AS register_charge_amt_4, register_charge_amt[5] AS register_charge_amt_5, register_charge_amt[6] AS register_charge_amt_6, register_charge_amt[7] AS register_charge_amt_7, register_charge_amt[14] AS register_charge_amt_14, register_charge_amt[30] AS register_charge_amt_30, IF(register_charge_amt[1] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_1_total, IF(register_charge_amt[2] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_2_total, IF(register_charge_amt[3] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_3_total, IF(register_charge_amt[4] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_4_total, IF(register_charge_amt[5] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_5_total, IF(register_charge_amt[6] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_6_total, IF(register_charge_amt[7] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_7_total, IF(register_charge_amt[14] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_14_total, IF(register_charge_amt[30] IS NULL, 0, register_reten_cnt[1]) AS register_charge_reten_cnt_30_total FROM mt_ads.ads_decismart_reten_ltv_df a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE dt = ( SELECT MAX(dt) FROM mt_ads.ads_decismart_reten_ltv_df WHERE ${appname} AND ${date_type} ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${new_type} AND ${install_label} AND ${os} AND ${channel}\n",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300173",
    "ds_schema": "ba",
    "set_name": "用户概览-指标汇总-用户留存ltv数据集",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, network_group, register_reten_cnt[1] as register_reten_cnt, register_charge_amt[30] as register_charge_day30, register_charge_amt[31] as register_charge_day60, register_charge_amt[32] as register_charge_day90, register_charge_amt[33] as register_charge_day180, pure_reten_cnt[1] as pure_reten_day1, pure_reten_cnt[2] as pure_reten_day2, pure_reten_cnt[7] as pure_reten_day7, pure_reten_cnt[30] as pure_reten_day30, old_reten_cnt[1] as old_reten_day1, old_reten_cnt[2] as old_reten_day2, old_reten_cnt[7] as old_reten_day7, old_reten_cnt[30] as old_reten_day30, active_reten_cnt[1] as active_reten_day1, active_reten_cnt[2] as active_reten_day2, active_reten_cnt[7] as active_reten_day7, active_reten_cnt[30] as active_reten_day30, recurring_reten_cnt[1] as recurring_reten_day1, recurring_reten_cnt[2] as recurring_reten_day2, recurring_reten_cnt[7] as recurring_reten_day7, recurring_reten_cnt[30] as recurring_reten_day30 from mt_ads.ads_decismart_reten_ltv_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group}",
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
      "region",
      "network_group"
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
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300174",
    "ds_schema": "ba",
    "set_name": "实时指标卡mla——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT max(online_num) AS online_num, max(online_num) AS pcu , ROUND(sum(online_num) /(max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_cube_view_mla WHERE point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name}",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_mla",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla"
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
    "dataset_id": "300175",
    "ds_schema": "ba",
    "set_name": "实时趋势图mla——pcu/acu",
    "set_type": "sql",
    "set_sql": "WITH t AS( SELECT logymd, point, country, region , SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view_mla WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point), t_pcu AS( SELECT logymd, point, SUM(online_num) AS online_num , MAX(SUM(online_num)) OVER(PARTITION BY logymd ORDER BY point) AS pcu , AVG(SUM(online_num)) OVER (PARTITION BY logymd ORDER BY point) AS acu FROM t GROUP BY logymd, point), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu , online_num_acu / (point + 1) AS acu FROM ( SELECT *, max(pcu) OVER (PARTITION BY logymd ORDER BY point) AS max_pcu , sum(online_num) OVER (PARTITION BY logymd ORDER BY point) AS online_num_acu FROM ( SELECT COALESCE(t_pcu.logymd, t_incr.logymd) AS logymd , COALESCE(t_pcu.point, t_incr.point) AS point , COALESCE(t_pcu.online_num, 0) AS online_num , COALESCE(t_pcu.pcu, 0) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point ) t ) t ) SELECT logymd, point, online_num, pcu, acu FROM t_all WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT_EACH}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) ORDER BY logymd, point",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_mla",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla"
    ],
    "dim_tables": [
      "mt_dim.dim_point"
    ],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla",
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
    "dataset_id": "300176",
    "ds_schema": "ba",
    "set_name": "实时分区域数据mla——pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT region, max(online_num) AS pcu , ROUND(sum(online_num) /(max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_cube_view_mla WHERE point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY region",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_mla",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla"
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
    "dataset_id": "300177",
    "ds_schema": "ba",
    "set_name": "实时分国家数据mla—pcu/acu",
    "set_type": "sql",
    "set_sql": "SELECT country, max(online_num) AS pcu , ROUND(sum(online_num) /(max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_cube_view_mla WHERE point <=( SELECT IF(${IS_USE_CURRENT_POINT}, floor((HOUR(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country ",
    "wide_table": "mt_ads_realtime.realtime_online_cube_view_mla",
    "fact_tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online_cube_view_mla"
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
    "dataset_id": "300178",
    "ds_schema": "ba",
    "set_name": "实时概览指标卡-新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, region, country, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} and ${appname}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} AND point <=( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) GROUP BY logymd, region, country",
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
    "dataset_id": "300179",
    "ds_schema": "ba",
    "set_name": "实时趋势图——新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, country, region, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d, point FROM mt_ads_realtime.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} and ${appname}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}",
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
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300180",
    "ds_schema": "ba",
    "set_name": "实时分区域数据NEW——新增留存",
    "set_type": "sql",
    "set_sql": "select country, region, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt_7d) AS login_day_cnt_7d, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d from( select granularity_type, date_type, appname, logymd, point, country, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d from mt_ads_realtime.realtime_create_role_retention) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country, region",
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
    "dataset_id": "300181",
    "ds_schema": "ba",
    "set_name": "实时指标汇总-包含留存",
    "set_type": "sql",
    "set_sql": "SELECT CASE WHEN t1.region IS NOT NULL THEN t1.region WHEN t2.region IS NOT NULL THEN t2.region END AS region , CASE WHEN t1.country IS NOT NULL THEN t1.country WHEN t2.country IS NOT NULL THEN t2.country END AS country, t1.active_cnt, t1.create_role_cnt, t1.recurring_cnt, t1.charge_amt , t1.create_role_day_cnt, t1.login_day_cnt, t1.create_role_day_cnt_7d, t1.login_day_cnt_7d, t2.pcu, t2.acu FROM( SELECT country, region, max(active_cnt) AS active_cnt , max(create_role_cnt) AS create_role_cnt, max(recurring_cnt) AS recurring_cnt , max(charge_amt) AS charge_amt, null AS pcu, null AS acu, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d, max(login_day_cnt_7d) AS login_day_cnt_7d FROM ( SELECT granularity_type, date_type, appname, logymd, point , country, day_cnt AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_login UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, day_cnt AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_create_role UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, day_cnt AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_recurring UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , day_amt AS charge_amt, null AS pcu, null AS acu, null AS create_role_day_cnt, null AS login_day_cnt, null AS create_role_day_cnt_7d, null AS login_day_cnt_7d FROM mt_ads_realtime.realtime_charge UNION ALL SELECT granularity_type, date_type, appname, logymd, point , country, null AS active_cnt, null AS create_role_cnt, null AS recurring_cnt , null AS charge_amt, null AS pcu, null AS acu, create_role_day_cnt, login_day_cnt, create_role_day_cnt_7d, login_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention) a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country_new WHERE ${definition_type} AND ${appname}) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region) t1 FULL JOIN ( SELECT country, region, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu FROM mt_ads_realtime.realtime_online_cube_view_mla WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country, region ) t2 ON t1.country = t2.country AND t1.region = t2.region ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_ads_realtime.realtime_online_cube_view_mla"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role_retention",
      "mt_ads_realtime.realtime_online_cube_view_mla",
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
    "dataset_id": "300182",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[30] as register_reten_cnt_30 from mt_ads.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads.ads_decismart_reten_ltv_df where ${appname} and ${date_type}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}",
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
      "date_type",
      "logymd",
      "granularity_type",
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
    "dataset_id": "300183",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by date_range ${pushdown_dims} ",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "pushdown_dims",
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
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300184",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——活跃",
    "set_type": "sql",
    "set_sql": "SELECT five_min.logymd as logymd,five_min.point as point,five_min.day_cnt as day_cnt,hour.point_cnt as point_cnt FROM( SELECT logymd, point, sum(point_cnt) AS point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_login a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN ( SELECT logymd, point, sum(point_cnt) as point_cnt FROM mt_ads_realtime.realtime_login_hour a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} GROUP BY logymd,point) as hour on five_min.logymd = hour.logymd and five_min.point = hour.point",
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
    "dataset_id": "300185",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——新增",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_cnt) AS point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_create_role a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} ) AS tempView GROUP BY logymd, point",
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
    "dataset_id": "300186",
    "ds_schema": "ba",
    "set_name": "实时趋势图——回流",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_cnt) AS point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN day_cnt ELSE 0 END) AS day_cnt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_cnt, day_cnt FROM mt_ads_realtime.realtime_recurring a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} ) AS tempView GROUP BY logymd, point",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300187",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——收入",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(point_amt) AS point_amt, sum(CASE WHEN original_point = max_point_in_hour THEN day_amt ELSE 0 END) AS day_amt FROM( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, country, region, point_amt, day_amt FROM mt_ads_realtime.realtime_charge a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} ) AS tempView GROUP BY logymd, point",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300188",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——pcu/acu",
    "set_type": "sql",
    "set_sql": "WITH t AS( SELECT logymd, point, country, region , SUM(online_num) AS online_num FROM mt_ads_realtime.realtime_online_cube_view WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY logymd, country, region, point), t_pcu AS( SELECT logymd, point, SUM(online_num) AS online_num , MAX(SUM(online_num)) OVER(PARTITION BY logymd ORDER BY point) AS pcu , AVG(SUM(online_num)) OVER (PARTITION BY logymd ORDER BY point) AS acu FROM t GROUP BY logymd, point), t_incr AS ( SELECT t2.logymd, t2.country, t1.point FROM ( SELECT point FROM mt_dim.dim_point) t1 CROSS JOIN ( SELECT logymd, country FROM t GROUP BY logymd, country ) t2 ), t_all AS ( SELECT logymd, point, online_num, max_pcu AS pcu , online_num_acu / (point + 1) AS acu FROM ( SELECT *, max(pcu) OVER (PARTITION BY logymd ORDER BY point) AS max_pcu , sum(online_num) OVER (PARTITION BY logymd ORDER BY point) AS online_num_acu FROM ( SELECT COALESCE(t_pcu.logymd, t_incr.logymd) AS logymd , COALESCE(t_pcu.point, t_incr.point) AS point , COALESCE(t_pcu.online_num, 0) AS online_num , COALESCE(t_pcu.pcu, 0) AS pcu FROM t_pcu FULL JOIN t_incr ON t_pcu.logymd = t_incr.logymd AND t_pcu.point = t_incr.point ) t ) t ) SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN online_num ELSE 0 END) AS online_num, sum(CASE WHEN original_point = max_point_in_hour THEN pcu ELSE 0 END) AS pcu, sum(CASE WHEN original_point = max_point_in_hour THEN acu ELSE 0 END) AS acu FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, MAX(online_num) OVER (PARTITION BY logymd, FLOOR(point / 12)) as online_num, pcu, acu FROM t_all WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT_EACH}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512))) AS tempView GROUP BY logymd, point",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300189",
    "ds_schema": "ba",
    "set_name": "移动端分区域汇总",
    "set_type": "sql",
    "set_sql": "SELECT COALESCE(t1.country, t2.country, t3.country) AS country, COALESCE(t1.region, t2.region, t3.region) AS region, t1.day_cnt AS login_day_cnt, t2.day_amt AS charge_day_amt, t3.day_cnt AS create_role_day_cnt FROM( SELECT country, region, max(day_cnt) as day_cnt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt FROM mt_ads_realtime.realtime_login) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region ) t1 FULL JOIN ( SELECT country, region, max(day_amt) as day_amt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_amt, day_amt FROM mt_ads_realtime.realtime_charge) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region ) t2 ON t1.country = t2.country AND t1.region = t2.region FULL JOIN ( SELECT country, region, max(day_cnt) as day_cnt FROM ( SELECT granularity_type, date_type, appname, logymd, point, country, network, point_cnt, day_cnt FROM mt_ads_realtime.realtime_create_role) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} GROUP BY country, region ) t3 ON (t1.country = t3.country AND t1.region = t3.region) OR (t2.country = t3.country AND t2.region = t3.region) ",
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
    "dataset_id": "300190",
    "ds_schema": "ba",
    "set_name": "移动端国家分区域",
    "set_type": "sql",
    "set_sql": "WITH login_data AS( select country, max(day_cnt) as login_day_cnt from mt_ads_realtime.realtime_login a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country ), charge_data AS ( select country, max(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country ), create_role_data AS ( select country, max(day_cnt) as create_role_day_cnt from mt_ads_realtime.realtime_create_role a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country ), recurring_data AS ( select country, max(day_cnt) as recurring_day_cnt from mt_ads_realtime.realtime_recurring a left outer join ( select region, country_type, definition_type, country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by country ), online_data AS ( SELECT country, max(online_num) AS pcu, ROUND(sum(online_num) / (max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_cube_view WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512) ) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} GROUP BY country ) SELECT COALESCE(a.country, b.country, c.country, d.country, e.country) AS country, a.login_day_cnt, b.charge_day_amt, c.create_role_day_cnt, d.recurring_day_cnt, e.pcu, e.acu FROM login_data a FULL JOIN charge_data b ON a.country = b.country FULL JOIN create_role_data c ON COALESCE(a.country, b.country) = c.country FULL JOIN recurring_data d ON COALESCE(a.country, b.country, c.country) = d.country FULL JOIN online_data e ON COALESCE(a.country, b.country, c.country, d.country) = e.country ",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_online_cube_view"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_ads_realtime.realtime_create_role",
      "mt_ads_realtime.realtime_recurring",
      "mt_ads_realtime.realtime_online_cube_view",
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
    "dataset_id": "300191",
    "ds_schema": "ba",
    "set_name": "移动端国家分区域pcu、acu的总计栏目的计算",
    "set_type": "sql",
    "set_sql": "SELECT max(online_num) AS pcu , ROUND(sum(online_num) /(max(point) + 1)) AS acu FROM mt_ads_realtime.realtime_online_cube_view WHERE point <= ( SELECT if(${IS_USE_CURRENT_POINT}, floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00')) * 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))) / 300), 512)) AND ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name}",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300192",
    "ds_schema": "ba",
    "set_name": "实时概览-指标卡-ARPU",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select point, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and point <=( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point), t_charge_view as( select point, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country_new where ${definition_type} and ${appname}) b on a.country = b.country_code where ${logymd} and point <= ( SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by point) select charge_day_amt, dau_day_cnt from ( select charge_day_amt, dau_day_cnt, RANK() OVER ( ORDER BY charge.point DESC) AS rnk from t_charge_view charge inner join t_dau_view dau on charge.point = dau.point) tt1 where rnk = 1",
    "wide_table": "mt_ads_realtime.realtime_login",
    "fact_tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge"
    ],
    "dim_tables": [
      "mt_dim.dim_country_new"
    ],
    "tables": [
      "mt_ads_realtime.realtime_login",
      "mt_ads_realtime.realtime_charge",
      "mt_dim.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "appname",
      "logymd",
      "IS_USE_CURRENT_POINT",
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
    "dataset_id": "300193",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——arpu",
    "set_type": "sql",
    "set_sql": "with t_dau_view as( select logymd, point, sum(point_cnt) as dau_point_cnt, sum(day_cnt) as dau_day_cnt from mt_ads_realtime.realtime_login a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point), t_dau_hour_view as( select logymd, point, sum(point_cnt) as dau_point_cnt from mt_ads_realtime.realtime_login_hour a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point), t_charge_view as( select logymd, point, sum(point_amt) as charge_point_amt, sum(day_amt) as charge_day_amt from mt_ads_realtime.realtime_charge a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd, point), t_view as( select COALESCE(dau.logymd, charge.logymd) as logymd, COALESCE(dau.point, charge.point) as point, charge_point_amt, dau_point_cnt, charge_day_amt, dau_day_cnt from t_charge_view charge full join t_dau_view dau on charge.logymd = dau.logymd and charge.point = dau.point) SELECT five_min.logymd as logymd, five_min.point as point, five_min.charge_point_amt as charge_point_amt, hour.dau_point_cnt as dau_point_cnt, five_min.charge_day_amt as charge_day_amt, five_min.dau_day_cnt as dau_day_cnt from ( SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN charge_point_amt ELSE 0 END) AS charge_point_amt, sum(CASE WHEN original_point = max_point_in_hour THEN dau_point_cnt ELSE 0 END) AS dau_point_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN charge_day_amt ELSE 0 END) AS charge_day_amt, sum(CASE WHEN original_point = max_point_in_hour THEN dau_day_cnt ELSE 0 END) AS dau_day_cnt FROM ( SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, SUM(charge_point_amt) OVER (PARTITION BY logymd, FLOOR(point / 12)) as charge_point_amt, dau_point_cnt, charge_day_amt, dau_day_cnt from t_view ) AS tempView GROUP BY logymd, point) as five_min LEFT OUTER JOIN t_dau_hour_view as hour on five_min.logymd = hour.logymd and five_min.point = hour.point",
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
    "dataset_id": "300194",
    "ds_schema": "ba",
    "set_name": "移动端实时趋势图——新增留存",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, sum(CASE WHEN original_point = max_point_in_hour THEN login_day_cnt ELSE 0 END) AS login_day_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN create_role_day_cnt ELSE 0 END) AS create_role_day_cnt, sum(CASE WHEN original_point = max_point_in_hour THEN login_day_cnt_7d ELSE 0 END) AS login_day_cnt_7d, sum(CASE WHEN original_point = max_point_in_hour THEN create_role_day_cnt_7d ELSE 0 END) AS create_role_day_cnt_7d from(SELECT logymd, FLOOR(point / 12) AS point, point as original_point, MAX(point) OVER (PARTITION BY logymd, FLOOR(point / 12)) as max_point_in_hour, login_day_cnt, create_role_day_cnt, login_day_cnt_7d, create_role_day_cnt_7d FROM mt_ads_realtime.realtime_create_role_retention a LEFT JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region}) AS tempView GROUP BY logymd,point",
    "wide_table": "mt_ads_realtime.realtime_create_role_retention",
    "fact_tables": [
      "mt_ads_realtime.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_create_role_retention",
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
    "dataset_id": "300195",
    "ds_schema": "ba",
    "set_name": "游戏资源-英雄数据SQLTemplate",
    "set_type": "sql",
    "set_sql": " select concat(\"[\", heroid, \",'total'] as heroid,[\", resource_array, \",sum(resoure_active_cnt)] as hero_active_cnt\") from( select group_concat(concat(\"'\", heroid), \"'\") as heroid, group_concat(concat(\"sum(resource_array[\" , hero_order, \"])\")) as resource_array from mt_dim.dim_gamebi_hero_config) tempView",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_gamebi_hero_config"
    ],
    "tables": [
      "mt_dim.dim_gamebi_hero_config"
    ],
    "placeholders": [],
    "variables": [],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300196",
    "ds_schema": "ba",
    "set_name": "经营概览-纯净新增次、7、30留",
    "set_type": "sql",
    "set_sql": "with t_reten as ( SELECT date_range AS logymd, country, b.region AS region, network, register_cnt, pure_register_cnt, active_cnt, active_cnt_30days, pay_cnt, pay_amt, active_pay_30d_cnt, active_register_pay_30d_cnt, active_register_30d_cnt, recurring_cnt_30days, nologin_cnt_30days, register_reten_cnt[1] AS register_day1, register_reten_cnt[2] AS register_day2, register_reten_cnt[3] AS register_day3, register_reten_cnt[4] AS register_day7, register_reten_cnt[5] AS register_day14, register_reten_cnt[6] AS register_day30, recurring_reten_cnt[1] AS recurring_day1, recurring_reten_cnt[2] AS recurring_day2, recurring_reten_cnt[3] AS recurring_day3, recurring_reten_cnt[4] AS recurring_day7, recurring_reten_cnt[5] AS recurring_day14, recurring_reten_cnt[6] AS recurring_day30, pure_reten_cnt[1] AS pure_reten_day1, pure_reten_cnt[2] AS pure_reten_day2, pure_reten_cnt[4] AS pure_reten_day7, pure_reten_cnt[6] AS pure_reten_day30, IF(pure_reten_cnt[2] IS NOT NULL, pure_reten_cnt[1], NULL) AS pure_reten_day2_total, IF(pure_reten_cnt[4] IS NOT NULL, pure_reten_cnt[1], NULL) AS pure_reten_day7_total, IF(pure_reten_cnt[6] IS NOT NULL, pure_reten_cnt[1], NULL) AS pure_reten_day30_total, old_reten_cnt[1] AS old_reten_day1, old_reten_cnt[2] AS old_reten_day2, old_reten_cnt[4] AS old_reten_day7, old_reten_cnt[6] AS old_reten_day30, IF(old_reten_cnt[2] IS NOT NULL, old_reten_cnt[1], NULL) AS old_reten_day2_total, IF(old_reten_cnt[4] IS NOT NULL, old_reten_cnt[1], NULL) AS old_reten_day7_total, IF(old_reten_cnt[6] IS NOT NULL, old_reten_cnt[1], NULL) AS old_reten_day30_total, IF(register_reten_cnt[2] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_2_total, IF(register_reten_cnt[4] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_7_total, IF(register_reten_cnt[6] IS NULL, 0, register_reten_cnt[1]) AS register_reten_cnt_30_total, register_reten_cnt[2] AS register_reten_cnt_2, register_reten_cnt[4] AS register_reten_cnt_7, register_reten_cnt[6] AS register_reten_cnt_30 FROM mt_ads.ads_gamebi_roger_primary_di a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} ), t_pay_reten as ( SELECT logymd, country, b.region AS region, IF(pay_reten_cnt[2] IS NULL, NULL, pay_reten_cnt[1]) AS pay_reten_cnt_2_total, IF(pay_reten_cnt[7] IS NULL, NULL, pay_reten_cnt[1]) AS pay_reten_cnt_7_total, IF(pay_reten_cnt[30] IS NULL, NULL, pay_reten_cnt[1]) AS pay_reten_cnt_30_total, pay_reten_cnt[2] AS pay_reten_cnt_2, pay_reten_cnt[7] AS pay_reten_cnt_7, pay_reten_cnt[30] AS pay_reten_cnt_30 FROM mt_ads.ads_decismart_pay_reten_di a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} ) SELECT coalesce(a.logymd,b.logymd) as logymd, coalesce(a.country,b.country) as country, coalesce(a.region,b.region) as region, network, register_cnt, pure_register_cnt, active_cnt, active_cnt_30days, pay_cnt, pay_amt, active_pay_30d_cnt, active_register_pay_30d_cnt, active_register_30d_cnt, recurring_cnt_30days, nologin_cnt_30days, register_day1, register_day2, register_day3, register_day7, register_day14, register_day30, recurring_day1, recurring_day2, recurring_day3, recurring_day7, recurring_day14, recurring_day30, pure_reten_day1, pure_reten_day2, pure_reten_day7, pure_reten_day30, pure_reten_day2_total, pure_reten_day7_total, pure_reten_day30_total, old_reten_day1, old_reten_day2, old_reten_day7, old_reten_day30, old_reten_day2_total, old_reten_day7_total, old_reten_day30_total, register_reten_cnt_2_total, register_reten_cnt_7_total, register_reten_cnt_30_total, register_reten_cnt_2, register_reten_cnt_7, register_reten_cnt_30, pay_reten_cnt_2_total, pay_reten_cnt_7_total, pay_reten_cnt_30_total, pay_reten_cnt_2, pay_reten_cnt_7, pay_reten_cnt_30 FROM t_reten a FULL JOIN t_pay_reten b ON a.logymd = b.logymd AND a.region = b.region AND a.country = b.country\n",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_ads.ads_decismart_pay_reten_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_di",
      "mt_ads.ads_decismart_pay_reten_di",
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
      }
    ],
    "unmatched_placeholders": [
      "region"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300197",
    "ds_schema": "ba",
    "set_name": "mcgg二级离线数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, online_dur, active_cnt, recurring_cnt_30days, nologin_cnt_30days, pay_cnt, pay_amt, if(new_type = 2, register_cnt, null) as simulator_register_cnt, if(new_type = 3, register_cnt, null) as pure_register_cnt, if(new_type = 4, register_cnt, null) as switch_register_cnt, if(new_type = 6, register_cnt, null) as gray_register_cnt from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} ",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300198",
    "ds_schema": "ba",
    "set_name": "mcgg二级离线数据集-月活跃度",
    "set_type": "sql",
    "set_sql": "WITH monthly_data AS( SELECT logymd, active_cnt, active_cnt_period, date_range as year_month, RANK() OVER( PARTITION BY date_range ORDER BY logymd DESC) as rn FROM mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}), latest_monthly_data AS ( SELECT logymd, year_month, active_cnt, active_cnt_period, DAY(logymd) as actual_days FROM monthly_data WHERE rn = 1 ) SELECT year_month as logymd, sum(active_cnt_period) as mau, sum(active_cnt) / max(actual_days)/ sum(active_cnt_period) as monthly_activity_ratio FROM latest_monthly_data group by year_month",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300199",
    "ds_schema": "ba",
    "set_name": "公共维度配置表dim_descimart_special_config",
    "set_type": "sql",
    "set_sql": "select * from mt_dim.dim_descimart_special_config where ${appname} and ${config_type}",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_descimart_special_config"
    ],
    "tables": [
      "mt_dim.dim_descimart_special_config"
    ],
    "placeholders": [
      "appname",
      "config_type"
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
        "variableName": "config_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300200",
    "ds_schema": "ba",
    "set_name": "mcgg pcu、auc",
    "set_type": "sql",
    "set_sql": "%{ #dims.contains('install_label') || #dims.contains('network_group') ? 'select null as logymd,null as region,null as country,null as pcu,null as acu,null as network_group,null as install_label where 1=2' : 'select logymd, region, country, pcu, acu from mt_ads.ads_gamebi_roger_primary_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${definition_type} and ${grouping_name} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}'}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di"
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
        "variableName": "definition_type"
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
        "variableName": "new_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "install_label"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "os"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "channel"
      }
    ],
    "unmatched_placeholders": [
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300201",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合mcgg_pro",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(online_dur) online_dur, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[5]) AS pure_reten_day14, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30, sum(if(new_type = 2, register_cnt, null)) as simulator_register_cnt, sum(if(new_type = 3, register_cnt, null)) as pure_new_register_cnt, sum(if(new_type = 4, register_cnt, null)) as switch_register_cnt, sum(if(new_type = 6, register_cnt, null)) as gray_register_cnt from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by date_range ${pushdown_dims}",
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
    "dataset_id": "300202",
    "ds_schema": "ba",
    "set_name": "离线数据集合集二级指标mcgg_pro",
    "set_type": "sql",
    "set_sql": "select date_range ${pushdown_dims}, sum(indicator_map['carden_battle_cnt']) as carden_battle_cnt, sum(indicator_map['carden_caton_cnt']) as carden_caton_cnt, sum(indicator_map['network_stdping_cnt']) as network_stdping_cnt, sum(indicator_map['network_battle_cnt']) as network_battle_cnt, sum(indicator_map['network_timedelay_cnt']) as network_timedelay_cnt, sum(indicator_map['smallreconnect_per10min_cnt']) as smallreconnect_per10min_cnt, sum(indicator_map['smallreconnect_per10min_battle_cnt']) as smallreconnect_per10min_battle_cnt, SUM(indicator_map['match_success_cnt_39'] + indicator_map['match_success_cnt_201'] + indicator_map['match_success_cnt_301'] + indicator_map['match_success_cnt_170']) as match_success_cnt, SUM(indicator_map['match_battle_cnt_39'] + indicator_map['match_battle_cnt_201'] + indicator_map['match_battle_cnt_301'] + indicator_map['match_battle_cnt_170']) as match_battle_cnt, SUM(indicator_map['match_success_time_39'] + indicator_map['match_success_time_201'] + indicator_map['match_success_time_301'] + indicator_map['match_success_time_170']) as match_success_time from mt_ads.ads_gamebi_roger_secondary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by date_range ${pushdown_dims}",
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
    "dataset_id": "300203",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as logymd ${pushdown_dims_exclude_logymd}, sum(active_cnt) / substr(logymd, 9, 2) as active_cnt_month, sum(active_cnt_period) as active_cnt_period, sum(pay_cnt_period) as pay_cnt_period, sum(active_cnt_90days) as active_cnt_90days, sum(vaild_user_cnt) as vaild_user_cnt, sum(vaild_user_online_dur) as vaild_user_online_dur, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(online_dur) as online_dur, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_cnt_total) as register_cnt_total, sum(pay_amt_exrate) as pay_amt_exrate, sum(actual_pay_amt) as actual_pay_amt, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by date_range,logymd ${pushdown_dims_exclude_logymd}",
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
    "dataset_id": "300204",
    "ds_schema": "ba",
    "set_name": "实时指标汇总-包含留存\\在线人数",
    "set_type": "sql",
    "set_sql": "SELECT CASE WHEN t1.province_key IS NOT NULL THEN t1.province_key WHEN t2.province_key IS NOT NULL THEN t2.province_key END AS province_key , CASE WHEN t1.city IS NOT NULL THEN t1.city WHEN t2.city IS NOT NULL THEN t2.city END AS city, t1.active_cnt, t1.create_role_cnt, t1.charge_amt, t1.create_role_day_cnt, t1.login_day_cnt, t1.create_role_day_cnt_7d, t1.login_day_cnt_7d, t2.pcu, t2.acu, t2.online_num FROM( SELECT city, province_key, province, max(active_cnt) AS active_cnt , max(create_role_cnt) AS create_role_cnt, max(charge_amt) AS charge_amt, max(create_role_day_cnt) AS create_role_day_cnt, max(login_day_cnt) AS login_day_cnt, max(create_role_day_cnt_7d) AS create_role_day_cnt_7d, max(login_day_cnt_7d) AS login_day_cnt_7d FROM ( SELECT granularity_type, date_type, appname, logymd, point , city, province, zone_type, day_cnt AS active_cnt, 0 AS create_role_cnt, 0 AS charge_amt, 0 AS create_role_day_cnt, 0 AS login_day_cnt, 0 AS create_role_day_cnt_7d, 0 AS login_day_cnt_7d FROM mt_ads_realtime_pre.realtime_login UNION ALL SELECT granularity_type, date_type, appname, logymd, point , city, province, zone_type, 0 AS active_cnt, day_cnt AS create_role_cnt, 0 AS charge_amt, 0 AS create_role_day_cnt, 0 AS login_day_cnt, 0 AS create_role_day_cnt_7d, 0 AS login_day_cnt_7d FROM mt_ads_realtime_pre.realtime_create_role UNION ALL SELECT granularity_type, date_type, appname, logymd, point , city, province, zone_type, 0 AS active_cnt, 0 AS create_role_cnt, day_amt AS charge_amt, 0 AS create_role_day_cnt, 0 AS login_day_cnt, 0 AS create_role_day_cnt_7d, 0 AS login_day_cnt_7d FROM mt_ads_realtime_pre.realtime_charge UNION ALL SELECT granularity_type, date_type, appname, logymd, point , city, province, zone_type, 0 AS active_cnt, 0 AS create_role_cnt, 0 AS charge_amt, create_role_day_cnt, login_day_cnt, create_role_day_cnt_7d, login_day_cnt_7d FROM mt_ads_realtime_pre.realtime_create_role_retention) a left outer join( select province_zh, city_code, province_code, definition_type, city_zh, city_level, province_key from mt_dim.dim_city where ${definition_type}) b on a.city = b.city_code and a.province = b.province_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and zone_type = 1 and ${city} and ${province} and ${city_level} GROUP BY city, province_key, province) t1 FULL JOIN ( WITH base_data AS ( SELECT a.city, a.province, b.province_key, a.online_num, a.point, -- 按分组找出point最大时的online_num ROW_NUMBER() OVER ( PARTITION BY a.city, a.province, b.province_key ORDER BY a.point DESC) AS rn FROM mt_ads_realtime_pre.realtime_online a LEFT OUTER JOIN ( SELECT province_zh, city_code, province_code, definition_type, city_zh, city_level, province_key FROM mt_dim.dim_city WHERE ${definition_type} ) b ON a.city = b.city_code AND a.province = b.province_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND zone_type = 1 AND ${city} AND ${province} AND ${city_level} ) SELECT city, province, province_key, max(online_num) AS pcu , sum(online_num) / (max(point) + 1) AS acu, MAX(CASE WHEN rn = 1 THEN online_num END) AS online_num, FROM base_data GROUP BY city, province, province_key ) t2 ON t1.city = t2.city AND t1.province_key = t2.province_key ",
    "wide_table": "mt_ads_realtime_pre.realtime_login",
    "fact_tables": [
      "mt_ads_realtime_pre.realtime_login",
      "mt_ads_realtime_pre.realtime_create_role",
      "mt_ads_realtime_pre.realtime_charge",
      "mt_ads_realtime_pre.realtime_create_role_retention"
    ],
    "dim_tables": [
      "mt_dim.dim_city"
    ],
    "tables": [
      "mt_ads_realtime_pre.realtime_login",
      "mt_ads_realtime_pre.realtime_create_role",
      "mt_ads_realtime_pre.realtime_charge",
      "mt_ads_realtime_pre.realtime_create_role_retention",
      "mt_dim.dim_city"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "city",
      "province",
      "city_level"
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
      "city",
      "province",
      "city_level"
    ],
    "unused_variables": [
      "country",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300205",
    "ds_schema": "ba",
    "set_name": "经分二级指标非cube数据",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, country, region, indicator_map from mt_ads_pre.ads_gamebi_roger_secondary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}",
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
        "variableName": "region"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300207",
    "ds_schema": "ba",
    "set_name": "底层基础概览cube表数据集",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, zone, array_sum(rendering_std_total) as rendering_std_total, array_sum(rendering_battle_cnt) as rendering_battle_cnt, array_sum(rendering_fill_total) as rendering_fill_total, array_sum(carden_caton_cnt) as carden_caton_cnt, array_sum(carden_battle_cnt) as carden_battle_cnt,(array_sum(memory_pss_total) - memory_pss_total[5]) as memory_pss_total, (array_sum(memory_battle_cnt) - memory_battle_cnt[5]) as memory_battle_cnt, array_sum(temperature_total) as temperature_total, ping_total, network_stdping_cnt, network_battle_cnt, reconnect_cnt, reconnect_battle_cnt, battle_begin_cnt, match_suc_cnt, match_trace_cnt, array_sum(user_storage_download_complete_cnt) as user_storage_download_complete_cnt, array_sum(user_download_login_cnt) as user_download_login_cnt, step40_cnt, step44_cnt, check_duration_mid, check_duration_75, noreslv_cnt, noreslv_total_cnt, login_sucess_cnt, if(login_sucess_cnt is not null, login_auth_cnt, null) as login_auth_cnt, logintime_total_cnt, logintime_cnt from mt_ads.ads_decismart_performance_cube_di where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${definition_type} and ${grouping_name} and ${country} and ${region} and ${zone}",
    "wide_table": "mt_ads.ads_decismart_performance_cube_di",
    "fact_tables": [
      "mt_ads.ads_decismart_performance_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_decismart_performance_cube_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "grouping_name",
      "country",
      "region",
      "zone"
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
        "variableName": "zone"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  }
]