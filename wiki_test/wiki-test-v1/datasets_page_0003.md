[
  {
    "dataset_id": "300432",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-礼物使用",
    "set_type": "sql",
    "set_sql": "WITH t_filter_item AS ( SELECT item_id, avg(send_gift_user_cnt) AS send_gift_user_cnt FROM ( SELECT logymd, item_id, SUM(send_gift_user_cnt) AS send_gift_user_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, entertype, send_gift_user_cnt, send_gift_cnt, gift_hot_val, grouping_name, item_name, item_quality, funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_gift_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id WHERE b.is_personalization_item = 1 AND b.item_type = 9 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND grouping_name = '(all)' GROUP BY logymd, item_id ) a GROUP BY item_id HAVING avg(send_gift_user_cnt) > 100 ), t_item AS ( SELECT logymd, item_id, MAX(item_name) AS item_name, SUM(send_gift_user_cnt) AS send_gift_user_cnt, SUM(send_gift_cnt) AS send_gift_cnt, SUM(gift_hot_val) AS gift_hot_val FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, entertype, send_gift_user_cnt, send_gift_cnt, gift_hot_val, grouping_name, item_name, item_quality, funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_gift_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id WHERE b.is_personalization_item = 1 AND b.item_type = 9 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} AND grouping_name = '(all)' GROUP BY logymd, item_id ) SELECT logymd, a.item_id, item_name, a.send_gift_user_cnt, send_gift_cnt, gift_hot_val FROM t_item a INNER JOIN t_filter_item b ON a.item_id = b.item_id",
    "wide_table": "mt_ads.ads_decismart_item_gift_di",
    "fact_tables": [
      "mt_ads.ads_decismart_item_gift_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_item_gift_di",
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
    "used_by_metrics": 1
  },
  {
    "dataset_id": "300433",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-礼物使用-赠礼入口",
    "set_type": "sql",
    "set_sql": "SELECT logymd, item_id, entertype, MAX(item_name) AS item_name, SUM(send_gift_user_cnt) AS send_gift_user_cnt, SUM(send_gift_cnt) AS send_gift_cnt, SUM(gift_hot_val) AS gift_hot_val FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, entertype, send_gift_user_cnt, send_gift_cnt, gift_hot_val, grouping_name, item_name, item_quality, funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_gift_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id WHERE b.is_personalization_item = 1 and b.item_type = 9 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} AND grouping_name = '(entertype)' GROUP BY logymd, item_id, entertype",
    "wide_table": "mt_ads.ads_decismart_item_gift_di",
    "fact_tables": [
      "mt_ads.ads_decismart_item_gift_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_item_cofing_df",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_item_gift_di",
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
  },
  {
    "dataset_id": "300434",
    "ds_schema": "ba",
    "set_name": "收入概览-个性化资源分析-全部资源转化漏斗",
    "set_type": "sql",
    "set_sql": "WITH t_active_cnt AS ( SELECT logymd, SUM(active_cnt) AS active_cnt FROM ( SELECT logymd, appname, granularity_type, date_type, date_range, grouping_name, country, pay_grade, active_cnt FROM mt_ads.ads_decismart_primary_cube_di ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${pay_grade} AND ${grouping_name} GROUP BY logymd ), t_item_info AS ( SELECT logymd, SUM(unlock_item_cnt) AS unlock_item_cnt, SUM(unlock_user_cnt) AS unlock_user_cnt, SUM(equip_user_cnt) AS equip_user_cnt, SUM(equip_start_battle_cnt) AS equip_start_battle_cnt, SUM(equip_hero_cnt) AS equip_hero_cnt, SUM(use_user_cnt) AS use_user_cnt, SUM(use_item_cnt) AS use_item_cnt FROM ( SELECT a.logymd, appname, granularity_type, date_type, a.item_id, country, pay_grade, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, use_item_cnt, use_user_cnt, equip_hero_cnt, equip_start_battle_cnt, item_name, b.item_type, item_type_name, item_quality, b.funnel_type, distribution_type, distribution_channel FROM mt_ads.ads_decismart_item_info_di a LEFT OUTER JOIN ( SELECT item_id, item_name, item_type, item_type_name, item_quality, funnel_type, distribution_type, distribution_channel, is_release_item, is_personalization_item FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_item_cofing_df WHERE logymd IS NOT NULL ) ) b ON a.item_id = b.item_id AND a.item_type = b.item_type WHERE a.is_personalization_item = 1 AND b.is_personalization_item = 1 ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network_group} AND ${pay_grade} AND ${register_dur} AND ${item_quality} AND ${item_id} AND ${item_name} AND ${item_type} GROUP BY logymd ) SELECT a.logymd, unlock_item_cnt, unlock_user_cnt, equip_user_cnt, equip_start_battle_cnt, equip_hero_cnt, use_user_cnt, use_item_cnt, b.active_cnt FROM t_item_info a LEFT JOIN t_active_cnt b ON a.logymd = b.logymd\n",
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
    "dataset_id": "300435",
    "ds_schema": "ba",
    "set_name": "目标监控-指标卡&趋势图",
    "set_type": "sql",
    "set_sql": "WITH actual AS ( SELECT logymd, actual_dau, actual_pay_amt_usd, appname, last_update_date, granularity_type, date_type FROM ( SELECT date_range AS logymd, actual_dau, actual_pay_amt_usd, appname, last_update_date, granularity_type, date_type FROM mt_ads.ads_decismart_actual_di ) t WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} ), target AS ( SELECT logymd, appname, metric_type, target_level, target_value FROM ( SELECT date_range AS logymd, appname, metric_type, target_level, target_value FROM mt_dim.dim_decismart_target_config WHERE ${appname} AND logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_target_config ) ) t WHERE ${appname} AND ${logymd} AND ${metric_type} AND ${target_level} ), join_t AS ( SELECT COALESCE(target.appname, actual.appname) AS appname, COALESCE(target.logymd, actual.logymd) AS logymd, last_update_date, target_value, actual_dau, actual_pay_amt_usd FROM target FULL JOIN actual ON target.appname = actual.appname AND target.logymd = actual.logymd ) SELECT logymd, MAX(last_update_date) AS last_update_date, SUM(target_value) AS target_value, SUM(actual_dau) AS actual_dau, SUM(actual_pay_amt_usd) AS actual_pay_amt_usd FROM join_t GROUP BY logymd\n",
    "wide_table": "mt_ads.ads_decismart_actual_di",
    "fact_tables": [
      "mt_ads.ads_decismart_actual_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_target_config"
    ],
    "tables": [
      "mt_ads.ads_decismart_actual_di",
      "mt_dim.dim_decismart_target_config"
    ],
    "placeholders": [
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "metric_type",
      "target_level"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "metric_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "target_level"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_logym",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300436",
    "ds_schema": "ba",
    "set_name": "目标监控-指标汇总",
    "set_type": "sql",
    "set_sql": "WITH actual AS ( SELECT logymd, actual_dau, actual_pay_amt_usd, appname, last_update_date, granularity_type, date_type FROM ( SELECT date_range AS logymd, actual_dau, actual_pay_amt_usd, appname, last_update_date, granularity_type, date_type FROM mt_ads.ads_decismart_actual_di ) t WHERE ${appname} AND ${logymd} AND ${granularity_type} AND ${date_type} ), target AS ( SELECT logymd, appname, target_level, target_dau, target_pay_amt_usd FROM ( SELECT date_range AS logymd, appname, target_level, IF(metric_type = 'dau', target_value, NULL) AS target_dau, IF(metric_type = 'pay_amt', target_value, NULL) AS target_pay_amt_usd FROM mt_dim.dim_decismart_target_config WHERE ${appname} AND logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_target_config ) ) t WHERE ${appname} AND ${logymd} AND ${target_level} ), join_t AS ( SELECT COALESCE(target.appname, actual.appname) AS appname, COALESCE(target.logymd, actual.logymd) AS logymd, last_update_date, target_level, target_dau, target_pay_amt_usd, actual_dau, actual_pay_amt_usd FROM target FULL JOIN actual ON target.appname = actual.appname AND target.logymd = actual.logymd ) SELECT appname, logymd, target_level, MAX(last_update_date) as last_update_date, MAX(actual_dau) AS actual_dau, MAX(actual_pay_amt_usd) AS actual_pay_amt_usd, SUM(target_dau) AS target_dau, SUM(target_pay_amt_usd) AS target_pay_amt_usd FROM join_t GROUP BY appname, logymd, target_level\n",
    "wide_table": "mt_ads.ads_decismart_actual_di",
    "fact_tables": [
      "mt_ads.ads_decismart_actual_di"
    ],
    "dim_tables": [
      "mt_dim.dim_decismart_target_config"
    ],
    "tables": [
      "mt_ads.ads_decismart_actual_di",
      "mt_dim.dim_decismart_target_config"
    ],
    "placeholders": [
      "appname",
      "logymd",
      "granularity_type",
      "date_type",
      "target_level"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "metric_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "target_level"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_logym",
        "variableName": "logymd"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "appname"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "metric_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300437",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-登录",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, roleid, zoneid, big_zoneid, first_value(country) over(partition by roleid order by `time` asc) as country, os, channel, point, date_type, appname, granularity_type, time FROM mt_ads_realtime.ads_realtime_login_detail_di WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${channel}), login_cnt AS( SELECT point, COUNT(DISTINCT roleid) AS point_cnt FROM base_data a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${country} and ${region} GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, b.point, b.point_cnt FROM login_cnt b CROSS JOIN max_point_cte m WHERE b.point <= m.max_point ORDER BY b.point ASC",
    "wide_table": "mt_ads_realtime.ads_realtime_login_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_login_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_login_detail_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "channel",
      "definition_type",
      "country",
      "region",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300438",
    "ds_schema": "ba",
    "set_name": "目标监控配置表",
    "set_type": "sql",
    "set_sql": "SELECT * FROM mt_dim.dim_decismart_target_dimension_config WHERE ${config_type} AND logymd IN ( SELECT MAX(logymd) FROM mt_dim.dim_decismart_target_dimension_config )\n",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_decismart_target_dimension_config"
    ],
    "tables": [
      "mt_dim.dim_decismart_target_dimension_config"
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
    "dataset_id": "300439",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-登录",
    "set_type": "sql",
    "set_sql": "WITH login_cnt AS( SELECT point, COUNT(DISTINCT roleid) AS point_cnt FROM hive.mt_dwd.dwd_decismart_realtime_login_detail a LEFT OUTER JOIN( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type}) b ON a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${channel} and ${country} and ${region} GROUP BY point), max_point_cte AS( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, b.point, b.point_cnt FROM login_cnt b CROSS JOIN max_point_cte m WHERE b.point <= m.max_point ORDER BY b.point ASC",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "channel",
      "country",
      "region",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300440",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-新增",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), dedup_role AS( SELECT roleid, zoneid, big_zoneid, country, os, channel, point, ROW_NUMBER() OVER (PARTITION BY roleid ORDER BY `time` ASC) AS rn FROM mt_ads_realtime.ads_realtime_create_role_detail_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type}), filtered_role AS ( SELECT roleid, zoneid, big_zoneid, country, os, channel, point FROM dedup_role WHERE rn = 1 ), filtered_with_dim AS ( SELECT a.point FROM filtered_role a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${big_zoneid} AND ${zoneid} AND ${os} AND ${region} AND ${country} AND ${channel} ), login_cnt AS ( SELECT point, SUM(1) AS cnt FROM filtered_with_dim GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN login_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point ORDER BY r.point ASC",
    "wide_table": "mt_ads_realtime.ads_realtime_create_role_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_create_role_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_create_role_detail_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300441",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-新增",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), dedup_role AS( SELECT roleid, zoneid, big_zoneid, country, os, channel, point, ROW_NUMBER() OVER (PARTITION BY roleid ORDER BY `time` ASC) AS rn FROM hive.mt_dwd.dwd_decismart_realtime_create_role_detail WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type}), filtered_role AS ( SELECT roleid, zoneid, big_zoneid, country, os, channel, point FROM dedup_role WHERE rn = 1 ), filtered_with_dim AS ( SELECT a.point FROM filtered_role a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${big_zoneid} AND ${zoneid} AND ${os} AND ${region} AND ${country} AND ${channel} ), login_cnt AS ( SELECT point, SUM(1) AS cnt FROM filtered_with_dim GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN login_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point ORDER BY r.point ASC",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "definition_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300442",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-收入",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), t_charge AS( SELECT roleid, zoneid, big_zoneid, os, channel, point, COALESCE(sub_pay_channel, 'unknown') AS sub_pay_channel, COALESCE(receipt_type, -99999) AS receipt_type, money, logymd, country FROM mt_ads_realtime.ads_realtime_charge_detail_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${big_zoneid} AND ${zoneid} AND ${os} AND ${country} AND ${channel}), receipt_mapping AS( SELECT d1.receipt_type, d1.pay_channel, d1.pay_channel_name FROM mt_dim.dim_receipt_mapping_di d1 INNER JOIN( SELECT MAX(logymd) AS logymd FROM mt_dim.dim_receipt_mapping_di WHERE logymd > '0' AND appid = 'ml') d2 ON d1.logymd = d2.logymd WHERE d1.appid = 'ml'), dim_country AS ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ), t_charge_with_channel AS ( SELECT t_charge.roleid, t_charge.zoneid, t_charge.big_zoneid, t_charge.country, t_charge.os, t_charge.channel, t_charge.point, t_charge.money, t_charge.receipt_type, IF( t_charge.sub_pay_channel IS NULL OR t_charge.sub_pay_channel = '', '-', t_charge.sub_pay_channel ) AS sub_pay_channel_raw, COALESCE(b.pay_channel_name, 'unknown') AS pay_channel FROM t_charge LEFT JOIN receipt_mapping b ON t_charge.receipt_type = b.pay_channel AND b.pay_channel <> 0 LEFT JOIN dim_country c ON t_charge.country = c.country_code WHERE ${region} ), t_charge_config AS ( SELECT roleid, zoneid, big_zoneid, country, os, channel, point, money, receipt_type, sub_pay_channel_raw, pay_channel, COALESCE( CASE WHEN LOWER(pay_channel) LIKE '%mt%' THEN 'mobapay' ELSE pay_channel END, 'unknown' ) AS pay_channel_config, CASE WHEN pay_channel LIKE '%ios%' OR pay_channel LIKE '%and%' THEN 2 ELSE 1 END AS pay_channel_type FROM t_charge_with_channel ), t_charge_final AS ( SELECT roleid, zoneid, big_zoneid, country, os, channel, point, money, pay_channel_config AS pay_channel, CONCAT_WS( '\\||', pay_channel_type, pay_channel_config, CASE WHEN pay_channel_config = 'unknown' THEN 'unknown' ELSE sub_pay_channel_raw END ) AS sub_pay_channel, pay_channel_type, CASE WHEN pay_channel_config = 'unknown' THEN 'unknown' ELSE sub_pay_channel_raw END AS sub_pay_channel_config_source FROM t_charge_config ), t_charge_filter AS ( SELECT roleid, zoneid, big_zoneid, country, os, channel, point, money, pay_channel, sub_pay_channel, pay_channel_type, sub_pay_channel_config_source FROM t_charge_final WHERE ${pay_channel} AND ${sub_pay_channel} ), login_cnt AS ( SELECT point, SUM(money)/ 100 AS cnt FROM t_charge_filter GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN login_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point ORDER BY r.point ASC",
    "wide_table": "mt_ads_realtime.ads_realtime_charge_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_charge_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_receipt_mapping_di",
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_charge_detail_di",
      "mt_dim.dim_receipt_mapping_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "country",
      "channel",
      "definition_type",
      "region",
      "pay_channel",
      "sub_pay_channel",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300443",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-收入",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), login_cnt AS( SELECT point, sum(money)/ 100 AS cnt FROM( select money, logymd, roleid, zoneid, big_zoneid, country, os, channel, point, date_type, appname, granularity_type, sub_pay_channel from hive.mt_dwd.dwd_decismart_realtime_charge_detail) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} and ${pay_channel} and ${sub_pay_channel} GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point ) SELECT '#{data_date}' as logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN login_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
      "channel",
      "pay_channel",
      "sub_pay_channel",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "pay_channel"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "sub_pay_channel"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300444",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-新增",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), online_cnt AS( SELECT point, sum(online_num-vp_online_num) AS cnt FROM( select logymd, zoneid, big_zoneid, country, os, point, date_type, appname, granularity_type, online_num, vp_online_num from mt_ads_realtime.ads_realtime_country_online_detail_di) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point ) SELECT '#{data_date}' as logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN online_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point ",
    "wide_table": "mt_ads_realtime.ads_realtime_country_online_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_country_online_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_country_online_detail_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300445",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-在线",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), online_cnt AS( SELECT point, sum(online_num) AS cnt FROM( select logymd, zoneid, big_zoneid, country, os, point, date_type, appname, granularity_type, online_num, grouping_name from hive.mt_ads.ads_decismart_realtime_zone_online) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and grouping_name = 'country' and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point ) SELECT '#{data_date}' as logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN online_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point ",
    "wide_table": "hive.mt_ads",
    "fact_tables": [
      "hive.mt_ads"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_ads",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300446",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-新增",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), t_login_td AS( SELECT t1.point, t1.roleid FROM ( SELECT roleid, zoneid, point, region, country, big_zoneid, os, channel, usercreateymd, row_number() OVER( PARTITION BY roleid ORDER BY TIME ASC ) AS rn FROM mt_ads_realtime.ads_realtime_login_detail_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} ) t1 WHERE t1.rn = 1 AND ${big_zoneid} AND ${zoneid} AND ${os} AND ${channel} AND ${region} AND ${country} AND usercreateymd NOT BETWEEN date_format(DATE_SUB('#{data_date}', 30), '%Y-%m-%d') AND date_format('#{data_date}', '%Y-%m-%d') ), t_login AS ( SELECT roleid FROM mt_ads_realtime.ads_realtime_login_detail_di WHERE logymd BETWEEN date_format(DATE_SUB('#{data_date}', 30), '%Y-%m-%d') AND date_format(DATE_SUB('#{data_date}', 1), '%Y-%m-%d') AND ${appname} AND ${granularity_type} AND ${date_type} GROUP BY roleid ), base_agg AS ( SELECT t1.point, SUM(1) AS point_cnt FROM t_login_td t1 LEFT JOIN t_login t2 ON t1.roleid = t2.roleid WHERE t2.roleid IS NULL GROUP BY t1.point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, r.point, l.point_cnt AS point_cnt, SUM(l.point_cnt) OVER( ORDER BY r.point ASC ) AS day_cnt FROM point_range r LEFT JOIN base_agg l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point",
    "wide_table": "mt_ads_realtime.ads_realtime_login_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_login_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_login_detail_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "channel",
      "region",
      "country",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300447",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-新增",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), recurring_cnt AS( SELECT point, COUNT(DISTINCT roleid) AS point_cnt FROM( SELECT logymd, appname, granularity_type, date_type, roleid, zoneid, big_zoneid, country, os, channel, point FROM hive.mt_dwd.dwd_decismart_realtime_recurring_detail ) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${big_zoneid} AND ${zoneid} AND ${region} AND ${country} AND ${os} AND ${channel} GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, r.point, l.point_cnt AS point_cnt, SUM(l.point_cnt) OVER( order BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN recurring_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "region",
      "country",
      "os",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300448",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-811实时监控",
    "set_type": "sql",
    "set_sql": "WITH netinfoping_cnt AS( SELECT point, COUNT(DISTINCT accountid) AS cnt FROM( SELECT logymd, appname, granularity_type, date_type, accountid, zoneid, big_zoneid, country, operator, province, errortype, point FROM mt_ads_realtime.ads_realtime_netinfoping_detail_di) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${big_zoneid} AND ${zoneid} AND ${region} AND ${country} AND ${operator} AND ${province} AND ${errortype} and errortype in (811, 812, 711, 712) GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, l.cnt AS point_cnt FROM netinfoping_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ",
    "wide_table": "mt_ads_realtime.ads_realtime_netinfoping_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_netinfoping_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_netinfoping_detail_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "region",
      "country",
      "operator",
      "province",
      "errortype",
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
        "valueBind": "qf_empty",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "operator"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "errortype"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "province"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300449",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-811实时监控",
    "set_type": "sql",
    "set_sql": "WITH netinfoping_cnt AS( SELECT point, COUNT(DISTINCT accountid) AS cnt FROM( SELECT logymd, appname, granularity_type, date_type, accountid, zoneid, big_zoneid, country, operator, province, errortype, point FROM hive.mt_dwd.dwd_decismart_realtime_netinfoping) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${big_zoneid} AND ${zoneid} AND ${region} AND ${country} AND ${operator} AND ${province} AND ${errortype} and errortype in (811, 812, 711, 712) GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, l.cnt AS point_cnt FROM netinfoping_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "region",
      "country",
      "operator",
      "province",
      "errortype",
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
        "valueBind": "qf_empty",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "operator"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "errortype"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "province"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300450",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-911",
    "set_type": "sql",
    "set_sql": "WITH battle_reconnect_cnt AS( SELECT point, COUNT(*) AS cnt FROM( SELECT logymd, appname, granularity_type, date_type, accountid, zoneid, big_zoneid, country, operator, province, battle_group, point FROM mt_ads_realtime.ads_realtime_battle_reconnect_detail_di) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${big_zoneid} AND ${zoneid} AND ${region} AND ${country} AND ${operator} AND ${province} AND ${battle_group} GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, l.cnt AS point_cnt FROM battle_reconnect_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ",
    "wide_table": "mt_ads_realtime.ads_realtime_battle_reconnect_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_battle_reconnect_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_battle_reconnect_detail_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "region",
      "country",
      "operator",
      "province",
      "battle_group",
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
        "valueBind": "qf_empty",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "operator"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "province"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300451",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-911",
    "set_type": "sql",
    "set_sql": "WITH battle_reconnect_cnt AS( SELECT point, COUNT(*) AS cnt FROM( SELECT logymd, appname, granularity_type, date_type, accountid, zoneid, big_zoneid, country, operator, province, battle_group, point FROM hive.mt_dwd.dwd_decismart_realtime_battle_reconnect) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${big_zoneid} AND ${zoneid} AND ${region} AND ${country} AND ${operator} AND ${province} AND ${battle_group} GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, l.cnt AS point_cnt FROM battle_reconnect_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "region",
      "country",
      "operator",
      "province",
      "battle_group",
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
        "valueBind": "qf_empty",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "operator"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_group"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "province"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300452",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-battle在线",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, user_online_num FROM mt_ads_realtime.ads_realtime_battle_online_pvptype_detail_di WHERE battle_group not in(55, 56, 57) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} and ${realpvptype} and ${battle_svrid} and ${battle_group}), battle_online_cnt AS( SELECT point, sum(user_online_num) AS point_cnt FROM base_data GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, b.point, b.point_cnt FROM battle_online_cnt b CROSS JOIN max_point_cte m WHERE b.point <= m.max_point ORDER BY b.point ASC",
    "wide_table": "mt_ads_realtime.ads_realtime_battle_online_pvptype_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_battle_online_pvptype_detail_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.ads_realtime_battle_online_pvptype_detail_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
      "channel",
      "realpvptype",
      "battle_svrid",
      "battle_group",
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
        "valueBind": "qf_empty",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "definition_type"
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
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
        "variableName": "battle_svrid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_group"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300453",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-battle在线",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, user_online_num FROM hive.mt_dwd.dwd_decismart_realtime_battle_online_pvptype WHERE battle_group not in(55, 56, 57) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} and ${realpvptype} and ${battle_svrid} and ${battle_group}), battle_online_cnt AS( SELECT point, sum(user_online_num) AS point_cnt FROM base_data GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, b.point, b.point_cnt FROM battle_online_cnt b CROSS JOIN max_point_cte m WHERE b.point <= m.max_point ORDER BY b.point ASC",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [],
    "tables": [
      "hive.mt_dwd"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
      "channel",
      "realpvptype",
      "battle_svrid",
      "battle_group",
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
        "valueBind": "qf_empty",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "definition_type"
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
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
        "variableName": "battle_svrid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "battle_group"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300454",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-网络满足率",
    "set_type": "sql",
    "set_sql": "WITH battle_end_cnt AS( SELECT point, SUM( CASE WHEN((ping120 + ping150 + ping200 + ping300 + ping500 + ping800) / ping_times) <= 0.05 THEN 1 ELSE 0 END) AS stdping_cnt, SUM(1) AS battle_cnt FROM( SELECT logymd, appname, granularity_type, date_type, country, ping120, ping150, ping200, ping300, ping500, ping800, ping_times, point FROM mt_ads_realtime.ads_realtime_battle_end_detail_di) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, l.stdping_cnt, l.battle_cnt FROM battle_end_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point",
    "wide_table": "mt_ads_realtime.ads_realtime_battle_end_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_battle_end_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_battle_end_detail_di",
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
        "valueBind": "qf_empty",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel",
      "big_zoneid",
      "zoneid"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300455",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-网络满足率",
    "set_type": "sql",
    "set_sql": "WITH battle_end_cnt AS( SELECT point, SUM(stdping_cnt) AS stdping_cnt, cast(SUM(battle_cnt) as decimal(38, 0)) AS battle_cnt FROM( SELECT logymd, appname, granularity_type, date_type, country, indicator_map['network_stdping_cnt'] as stdping_cnt, indicator_map['network_battle_cnt'] as battle_cnt, point FROM hive.mt_ads.ads_decismart_realtime_secondary_cube_di) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, l.stdping_cnt, l.battle_cnt FROM battle_end_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ",
    "wide_table": "hive.mt_ads",
    "fact_tables": [
      "hive.mt_ads"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_ads",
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
        "valueBind": "qf_empty",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel",
      "big_zoneid",
      "zoneid"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300456",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-LoginFailed在线监控",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, accountid FROM mt_ads_realtime.ads_realtime_loginfailed_detail_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel}), match_cnt AS( select point, count(accountid) as point_cnt from base_data group by point), max_point_cte AS( SELECT IF(${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point ) SELECT '#{data_date}' as logymd, l.point, l.point_cnt AS point_cnt FROM match_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ORDER BY l.point ASC ",
    "wide_table": "mt_ads_realtime.ads_realtime_loginfailed_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_loginfailed_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_loginfailed_detail_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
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
        "valueBind": "qf_ignore",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "matchid"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300457",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-LoginFailed在线监控",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, accountid FROM hive.mt_dwd.dwd_decismart_realtime_loginfailed a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel}), match_cnt AS( select point, count(accountid) as point_cnt from base_data group by point), max_point_cte AS( SELECT IF(${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point ) SELECT '#{data_date}' as logymd, l.point, l.point_cnt AS point_cnt FROM match_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ORDER BY l.point ASC ",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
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
        "valueBind": "qf_ignore",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "matchid"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300458",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-实时match在线人数",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, matchid, matchsuc, playernum FROM mt_ads_realtime.ads_realtime_match_svrinfo_detail_di WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} and matchid <= 50 and ${matchid}), match_cnt AS( select point, sum(num) as point_cnt from( select point, max(matchsuc) as num from base_data group by point, matchid) as a group by point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512 ) AS max_point ) SELECT '#{data_date}' as logymd, l.point, l.point_cnt point_cnt FROM match_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ORDER BY l.point ASC ",
    "wide_table": "mt_ads_realtime.ads_realtime_match_svrinfo_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_match_svrinfo_detail_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.ads_realtime_match_svrinfo_detail_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
      "channel",
      "matchid",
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
        "valueBind": "qf_empty",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "definition_type"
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300459",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-实时match在线人数",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, matchid, matchsuc, playernum FROM hive.mt_dwd.dwd_decismart_realtime_match_svrinfo WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} and matchid <= 50 and ${matchid}), match_cnt AS( select point, sum(num) as point_cnt from( select point, max(matchsuc) as num from base_data group by point, matchid) as a group by point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512 ) AS max_point ) SELECT '#{data_date}' as logymd, l.point, l.point_cnt point_cnt FROM match_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ORDER BY l.point ASC ",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [],
    "tables": [
      "hive.mt_dwd"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
      "channel",
      "matchid",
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
        "valueBind": "qf_empty",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "definition_type"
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300460",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-队列中等待匹配人数",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, matchid, matchsuc, playernum FROM mt_ads_realtime.ads_realtime_match_svrinfo_detail_di WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} and matchid <= 50 and ${matchid}), match_cnt AS( select point, sum(num) as point_cnt from( select point, max(playernum) as num from base_data group by point, matchid) as a group by point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point ) SELECT '#{data_date}' as logymd, l.point, l.point_cnt AS point_cnt FROM match_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ORDER BY l.point ASC",
    "wide_table": "mt_ads_realtime.ads_realtime_match_svrinfo_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_match_svrinfo_detail_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.ads_realtime_match_svrinfo_detail_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
      "channel",
      "matchid",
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
        "valueBind": "qf_empty",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "definition_type"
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300461",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-队列中等待匹配人数",
    "set_type": "sql",
    "set_sql": "WITH base_data AS( SELECT logymd, point, date_type, appname, granularity_type, matchid, matchsuc, playernum FROM hive.mt_dwd.dwd_decismart_realtime_match_svrinfo WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} and matchid <= 50 and ${matchid}), match_cnt AS( select point, sum(num) as point_cnt from( select point, max(playernum) as num from base_data group by point, matchid) as a group by point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point ) SELECT '#{data_date}' as logymd, l.point, l.point_cnt AS point_cnt FROM match_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ORDER BY l.point ASC",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [],
    "tables": [
      "hive.mt_dwd"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
      "channel",
      "matchid",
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
        "valueBind": "qf_empty",
        "variableName": "country"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_ignore",
        "variableName": "definition_type"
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "definition_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300462",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-匹配成功率",
    "set_type": "sql",
    "set_sql": "WITH match_end_cnt AS( SELECT point, SUM(CASE WHEN pvptype IN(1, 2, 4) AND quit_reason <> 15 THEN success ELSE 0 END) AS success_cnt, count(CASE WHEN pvptype IN (1, 2, 4) AND quit_reason <> 15 THEN 1 ELSE NULL END) AS battle_cnt FROM ( SELECT logymd, appname, granularity_type, date_type, country, pvptype, quit_reason, success, matchid, point FROM mt_ads_realtime.ads_realtime_match_end_detail_di) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${matchid} GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, success_cnt, battle_cnt FROM match_end_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ",
    "wide_table": "mt_ads_realtime.ads_realtime_match_end_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_match_end_detail_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.ads_realtime_match_end_detail_di",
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
      "matchid",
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
        "valueBind": "qf_empty",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel",
      "big_zoneid",
      "zoneid"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300463",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-匹配成功率",
    "set_type": "sql",
    "set_sql": "WITH match_end_cnt AS( SELECT point, SUM(CASE WHEN pvptype IN(1, 2, 4) AND quit_reason <> 15 THEN success ELSE 0 END) AS success_cnt, count(CASE WHEN pvptype IN (1, 2, 4) AND quit_reason <> 15 THEN 1 ELSE NULL END) AS battle_cnt FROM ( SELECT logymd, appname, granularity_type, date_type, country, pvptype, quit_reason, success, matchid, point FROM hive.mt_dwd.dwd_decismart_realtime_match_success) a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${region} AND ${country} AND ${matchid} GROUP BY point ), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) ) / 300 ), 512 ) AS max_point ) SELECT '#{data_date}' AS logymd, l.point, success_cnt, battle_cnt FROM match_end_cnt l CROSS JOIN max_point_cte m WHERE l.point <= m.max_point ",
    "wide_table": "hive.mt_dwd",
    "fact_tables": [
      "hive.mt_dwd"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_dwd",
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
      "matchid",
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
        "valueBind": "qf_empty",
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
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf_empty",
        "variableName": "zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "matchid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "os",
      "channel",
      "big_zoneid",
      "zoneid"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300464",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-在线",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), online_cnt AS( SELECT point, sum(online_num) AS cnt FROM( select logymd, zoneid, big_zoneid, country, os, point, date_type, appname, granularity_type, online_num, grouping_name from hive.mt_ads.ads_decismart_realtime_zone_online) a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and grouping_name = 'all' and ${big_zoneid} and ${zoneid} and ${os} and ${region} and ${country} and ${channel} GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512 ) AS max_point ) SELECT '#{data_date}' as logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN online_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point",
    "wide_table": "hive.mt_ads",
    "fact_tables": [
      "hive.mt_ads"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "hive.mt_ads",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
      "region",
      "country",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300465",
    "ds_schema": "ba",
    "set_name": "mlbb实时监控-新增",
    "set_type": "sql",
    "set_sql": "WITH point_range AS( SELECT generate_series AS point FROM TABLE(generate_series(0, 287))), online_cnt AS( SELECT point, sum(online_num-vp_online_num) AS cnt FROM( select logymd, zoneid, big_zoneid, os, point, date_type, appname, granularity_type, online_num, vp_online_num from mt_ads_realtime.ads_realtime_os_online_detail_di) a WHERE ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${big_zoneid} and ${zoneid} and ${os} and ${channel} GROUP BY point), max_point_cte AS ( SELECT IF( ${IS_USE_CURRENT_POINT_EACH}, FLOOR( ( HOUR(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 3600 + MINUTE(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00')) * 60 + SECOND(CONVERT_TZ(NOW(), @@system_time_zone, '-08:00'))) / 300), 512) AS max_point) SELECT '#{data_date}' as logymd, r.point, l.cnt AS point_cnt, SUM(COALESCE(l.cnt, 0)) OVER ( ORDER BY r.point ASC) AS day_cnt FROM point_range r LEFT JOIN online_cnt l ON r.point = l.point CROSS JOIN max_point_cte m WHERE r.point <= m.max_point",
    "wide_table": "mt_ads_realtime.ads_realtime_os_online_detail_di",
    "fact_tables": [
      "mt_ads_realtime.ads_realtime_os_online_detail_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.ads_realtime_os_online_detail_di"
    ],
    "placeholders": [
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "big_zoneid",
      "zoneid",
      "os",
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
        "valueBind": "qf",
        "variableName": "big_zoneid"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "zoneid"
      }
    ],
    "unmatched_placeholders": [
      "IS_USE_CURRENT_POINT_EACH"
    ],
    "unused_variables": [
      "country",
      "definition_type",
      "region"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "300466",
    "ds_schema": "ba",
    "set_name": "离线数据集带渠道，每日汇总DAU，收入，新增",
    "set_type": "sql",
    "set_sql": "SELECT date_range as date_range ${pushdown_dims}, SUM(register_cnt) AS register_cnt, SUM(active_cnt) AS active_cnt, SUM(pay_amt) AS pay_amt, SUM(recurring_cnt_30days) AS recurring_cnt_30days, SUM(pure_reten_cnt[1]) AS pure_reten_day1, SUM(IF(pure_reten_cnt[2] IS NOT NULL, pure_reten_cnt[1], NULL)) AS pure_reten_day2_total, SUM(IF(pure_reten_cnt[4] IS NOT NULL, pure_reten_cnt[1], NULL)) AS pure_reten_day7_total, SUM(IF(pure_reten_cnt[6] IS NOT NULL, pure_reten_cnt[1], NULL)) AS pure_reten_day30_total, SUM(pure_reten_cnt[2]) AS pure_reten_day2, SUM(pure_reten_cnt[4]) AS pure_reten_day7, SUM(pure_reten_cnt[6]) AS pure_reten_day30 FROM mt_ads.ads_decismart_primary_channel_di a LEFT OUTER JOIN ( SELECT region, country_type, definition_type, country_code FROM mt_dim.dim_country WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${channel} GROUP BY date_range ${pushdown_dims}\n",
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
      "pushdown_dims",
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
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "400000",
    "ds_schema": "ba",
    "set_name": "指标数据集",
    "set_type": "table",
    "set_sql": "metrics_new",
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
    "dataset_id": "400001",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di_us a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by date_range ${pushdown_dims}",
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
      "pushdown_dims",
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
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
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
    "dataset_id": "400003",
    "ds_schema": "ba",
    "set_name": "离线Roger二级指标cube",
    "set_type": "sql",
    "set_sql": "SELECT date_range ${pushdown_dims}, SUM(indicator_map['gamepackage_size_16g']) / 1024 AS gamepackage_size_16g, SUM(indicator_map['gamepackage_size_32g']) / 1024 AS gamepackage_size_32g, SUM(indicator_map['gamepackage_size_64g']) / 1024 AS gamepackage_size_64g, SUM(indicator_map['gamepackage_size_64g_more']) / 1024 AS gamepackage_size_64g_more, SUM(indicator_map['balance_cnt']) as balance_cnt, CAST(SUM(indicator_map['balance_battle_cnt']) AS DECIMAL(38, 0)) as balance_battle_cnt FROM mt_ads.ads_gamebi_roger_secondary_cube_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${definition_type} AND ${grouping_name} AND #{is_all} <> 1 GROUP BY date_range ${pushdown_dims} UNION SELECT date_range ${pushdown_dims}, SUM(indicator_map['gamepackage_size_16g']) / 1024 AS gamepackage_size_16g, SUM(indicator_map['gamepackage_size_32g']) / 1024 AS gamepackage_size_32g, SUM(indicator_map['gamepackage_size_64g']) / 1024 AS gamepackage_size_64g, SUM(indicator_map['gamepackage_size_64g_more']) / 1024 AS gamepackage_size_64g_more, SUM(indicator_map['balance_cnt']) as balance_cnt, CAST(SUM(indicator_map['balance_battle_cnt']) AS DECIMAL(38, 0)) as balance_battle_cnt FROM mt_ads.ads_gamebi_roger_secondary_cube_di WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${definition_type} AND grouping_name = '()' AND #{is_all} = 1 GROUP BY date_range ${pushdown_dims}\n",
    "wide_table": "mt_ads.ads_gamebi_roger_secondary_cube_di",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_secondary_cube_di"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_secondary_cube_di"
    ],
    "placeholders": [
      "pushdown_dims",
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
      "pushdown_dims",
      "grouping_name"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "400004",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线二级指标Primary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range ${pushdown_dims}, sum(indicator_map['battle_cnt_lvl9']) as battle_cnt_lvl9 , sum(indicator_map['carden_battle_cnt']) as carden_battle_cnt , sum(indicator_map['carden_battle_cnt_high']) as carden_battle_cnt_high , sum(indicator_map['carden_battle_cnt_hightall']) as carden_battle_cnt_hightall , sum(indicator_map['carden_battle_cnt_low']) as carden_battle_cnt_low , sum(indicator_map['carden_battle_cnt_mid']) as carden_battle_cnt_mid , sum(indicator_map['carden_caton_cnt']) as carden_caton_cnt , sum(indicator_map['carden_caton_cnt_high']) as carden_caton_cnt_high , sum(indicator_map['carden_caton_cnt_hightall']) as carden_caton_cnt_hightall , sum(indicator_map['carden_caton_cnt_low']) as carden_caton_cnt_low , sum(indicator_map['carden_caton_cnt_mid']) as carden_caton_cnt_mid , sum(indicator_map['download_complete_cnt']) as download_complete_cnt , sum(indicator_map['download_login_cnt']) as download_login_cnt , sum(indicator_map['elec_battle_cnt']) as elec_battle_cnt , sum(indicator_map['elec_battle_cnt_high']) as elec_battle_cnt_high , sum(indicator_map['elec_battle_cnt_hightall']) as elec_battle_cnt_hightall , sum(indicator_map['elec_battle_cnt_low']) as elec_battle_cnt_low , sum(indicator_map['elec_battle_cnt_mid']) as elec_battle_cnt_mid , sum(indicator_map['elec_ma']) as elec_ma , sum(indicator_map['elec_ma_high']) as elec_ma_high , sum(indicator_map['elec_ma_hightall']) as elec_ma_hightall , sum(indicator_map['elec_ma_low']) as elec_ma_low , sum(indicator_map['elec_ma_mid']) as elec_ma_mid , sum(indicator_map['login_auth_cnt']) as login_auth_cnt , sum(indicator_map['login_sucess_cnt']) as login_sucess_cnt , sum(indicator_map['magic_battle_cnt_lvl9']) as magic_battle_cnt_lvl9 , sum(indicator_map['memory_battle_cnt']) as memory_battle_cnt , sum(indicator_map['memory_battle_cnt_2g_32bit']) as memory_battle_cnt_2g_32bit , sum(indicator_map['memory_battle_cnt_2g_64bit']) as memory_battle_cnt_2g_64bit , sum(indicator_map['memory_battle_cnt_6g_32bit']) as memory_battle_cnt_6g_32bit , sum(indicator_map['memory_battle_cnt_6g_64bit']) as memory_battle_cnt_6g_64bit , sum(indicator_map['memory_battle_cnt_6g_greater_32bit']) as memory_battle_cnt_6g_greater_32bit , sum(indicator_map['memory_battle_cnt_6g_greater_64bit']) as memory_battle_cnt_6g_greater_64bit , sum(indicator_map['memory_pss']) as memory_pss, sum(indicator_map['memory_pss_6g_32bit']) as memory_pss_6g_32bit, sum(indicator_map['memory_pss_6g_64bit']) as memory_pss_6g_64bit, sum(indicator_map['memory_pss_6g_greater_32bit']) as memory_pss_6g_greater_32bit, sum(indicator_map['memory_pss_6g_greater_64bit']) as memory_pss_6g_greater_64bit, sum(indicator_map['memory_pss_2g_32bit']) as memory_pss_2g_32bit , sum(indicator_map['memory_pss_2g_64bit']) as memory_pss_2g_64bit , sum(indicator_map['network_battle_cnt']) as network_battle_cnt , sum(indicator_map['network_stdping_cnt']) as network_stdping_cnt , sum(indicator_map['pure_register_cnt']) as pure_register_cnt , sum(indicator_map['ranklevel_grandmaster_cnt']) as ranklevel_grandmaster_cnt , sum(indicator_map['ranklevel_master_cnt']) as ranklevel_master_cnt , sum(indicator_map['magic_battle_cnt_lvl9']) as magic_battle_avg_dau from mt_ads_pre.ads_gamebi_roger_secondary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by date_range ${pushdown_dims}",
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
      "pushdown_dims",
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
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "400006",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(register_cnt) as register_cnt, sum(pure_register_cnt) as pure_register_cnt, sum(active_cnt) as active_cnt, sum(active_cnt_30days) as active_cnt_30days, sum(pay_cnt) as pay_cnt, sum(pay_amt) as pay_amt, sum(active_pay_30d_cnt) as active_pay_30d_cnt, sum(active_register_pay_30d_cnt) as active_register_pay_30d_cnt, sum(active_register_30d_cnt) as active_register_30d_cnt, sum(recurring_cnt_30days) as recurring_cnt_30days, sum(nologin_cnt_30days) as nologin_cnt_30days, sum(register_reten_cnt[1]) as register_day1, sum(register_reten_cnt[2]) as register_day2, sum(register_reten_cnt[3]) as register_day3, sum(register_reten_cnt[4]) as register_day7, sum(register_reten_cnt[5]) as register_day14, sum(register_reten_cnt[6]) as register_day30, sum(recurring_reten_cnt[1]) as recurring_day1, sum(recurring_reten_cnt[2]) as recurring_day2, sum(recurring_reten_cnt[3]) as recurring_day3, sum(recurring_reten_cnt[4]) as recurring_day7, sum(recurring_reten_cnt[5]) as recurring_day14, sum(recurring_reten_cnt[6]) as recurring_day30, sum(pure_reten_cnt[1]) AS pure_reten_day1, sum(pure_reten_cnt[2]) AS pure_reten_day2 , sum(pure_reten_cnt[4]) AS pure_reten_day7, sum(pure_reten_cnt[6]) AS pure_reten_day30, sum(old_reten_cnt[1]) AS old_reten_day1, sum(old_reten_cnt[2]) AS old_reten_day2, sum(old_reten_cnt[4]) AS old_reten_day7, sum(old_reten_cnt[6]) AS old_reten_day30 from mt_ads.ads_gamebi_roger_primary_di_us a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by date_range ${pushdown_dims}",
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
      "pushdown_dims",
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
    "unmatched_placeholders": [
      "pushdown_dims"
    ],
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
    "dataset_id": "800001",
    "ds_schema": "ba",
    "set_name": "实时指标卡——活跃",
    "set_type": "sql",
    "set_sql": "select\n\t\tlogymd,\n\t\tregion,\n\t\tcountry,\n\t\tnetwork,\n\t\tmax(day_cnt) as day_cnt\n\tfrom\n\t\t\tmlbb.realtime_login_test a\n\tleft outer join (\n\t\tselect\n\t\t\tregion,\n\t\t\tcountry_type ,\n\t\t\tdefinition_type ,\n\t\t\tcountry_code\n\t\tfrom\n\t\t\tmlbb.dim_country_new\n\t\twhere\n\t\t\tdefinition_type = 0 ) b on\n\t\ta.country = b.country_code\n\twhere\n\t\t${appname}\n\t\tand ${logymd}\n\t\tand ${granularity_type}\n\t\tand ${date_type}\n\t\tand ${region}\n\t\tand ${country}\n\t\tand point <= (\n\t\t\tSELECT\n\t\t\t\tif(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512))\n\tgroup by logymd,region,country,network",
    "wide_table": "mlbb.realtime_login_test",
    "fact_tables": [
      "mlbb.realtime_login_test",
      "mlbb.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_login_test",
      "mlbb.dim_country_new"
    ],
    "placeholders": [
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
      "definition_type",
      "real_point",
      "compare_real_point"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800002",
    "ds_schema": "ba",
    "set_name": "实时趋势图——活跃",
    "set_type": "sql",
    "set_sql": "SELECT logymd, point, country, region , sum(point_cnt) AS point_cnt, sum(day_cnt) AS day_cnt FROM mlbb.realtime_login_test a LEFT JOIN ( SELECT region, country_type, definition_type, country_code FROM mlbb.dim_country_new WHERE ${definition_type} ) b ON a.country = b.country_code WHERE ${logymd} AND ${appname} AND ${granularity_type} AND ${date_type} AND ${country} AND ${region} AND ${network} GROUP BY logymd, point, country, region, network",
    "wide_table": "mlbb.realtime_login_test",
    "fact_tables": [
      "mlbb.realtime_login_test",
      "mlbb.dim_country_new"
    ],
    "dim_tables": [],
    "tables": [
      "mlbb.realtime_login_test",
      "mlbb.dim_country_new"
    ],
    "placeholders": [
      "definition_type",
      "logymd",
      "appname",
      "granularity_type",
      "date_type",
      "country",
      "region",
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
      }
    ],
    "unmatched_placeholders": [
      "network"
    ],
    "unused_variables": [],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800003",
    "ds_schema": "ba",
    "set_name": "竞技中心趋势图",
    "set_type": "sql",
    "set_sql": "select case when ds0.logymd is not null then ds0.logymd when ds1.logymd is not null then ds1.logymd end as logymd, ds0.compet_appname, compet_act_cnt, compet_day_login_duration, compet_reten_cnt_2days, compet_reten_cnt_7days, compet_reten_cnt_30days, mlbb_act_cnt, mlbb_day_login_duration, mlbb_reten_cnt_2days, mlbb_reten_cnt_7days, mlbb_reten_cnt_30days from( select logymd, compet_appname, sum(compet_act_cnt) as compet_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(reten_cnt_2days) as compet_reten_cnt_2days, sum(reten_cnt_7days) as compet_reten_cnt_7days, sum(reten_cnt_30days) as compet_reten_cnt_30days from mt_ads.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${compet_appname} and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, compet_appname) ds0 full join ( select logymd, sum(compet_act_cnt) as mlbb_act_cnt, sum(compet_day_login_duration) as mlbb_day_login_duration, sum(reten_cnt_2days) as mlbb_reten_cnt_2days, sum(reten_cnt_7days) as mlbb_reten_cnt_7days, sum(reten_cnt_30days) as mlbb_reten_cnt_30days from mt_ads.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and compet_appname = '大盘' and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd) ds1 on ds0.logymd = ds1.logymd",
    "wide_table": "mt_ads.ads_mlbb_competitor_account_di",
    "fact_tables": [
      "mt_ads.ads_mlbb_competitor_account_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_mlbb_competitor_account_di",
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
    "dataset_id": "800004",
    "ds_schema": "ba",
    "set_name": "竞技中心指标汇总",
    "set_type": "sql",
    "set_sql": "select ${DYNAMIC_GROUPBY_DIMS}, sum(compet_act_cnt) as compet_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(compet_reten_cnt_2days) as compet_reten_cnt_2days, sum(compet_reten_cnt_7days) as compet_reten_cnt_7days, sum(compet_reten_cnt_30days) as compet_reten_cnt_30days, sum(mlbb_act_cnt) as mlbb_act_cnt, sum(mlbb_day_login_duration) as mlbb_day_login_duration, sum(mlbb_reten_cnt_2days) as mlbb_reten_cnt_2days, sum(mlbb_reten_cnt_7days) as mlbb_reten_cnt_7days, sum(mlbb_reten_cnt_30days) as mlbb_reten_cnt_30days from( select case when compet.logymd is not null then compet.logymd when mlbb.logymd is not null then mlbb.logymd end as logymd, case when compet.region is not null then compet.region when mlbb.region is not null then mlbb.region end as region, case when compet.country is not null then compet.country when mlbb.country is not null then mlbb.country end as country, compet.compet_appname, compet_act_cnt, compet_day_login_duration, compet_reten_cnt_2days, compet_reten_cnt_7days, compet_reten_cnt_30days, mlbb_act_cnt, mlbb_day_login_duration, mlbb_reten_cnt_2days, mlbb_reten_cnt_7days, mlbb_reten_cnt_30days from ( select logymd, region, country, compet_appname, sum(compet_act_cnt) as compet_act_cnt, sum(compet_day_login_duration) as compet_day_login_duration, sum(reten_cnt_2days) as compet_reten_cnt_2days, sum(reten_cnt_7days) as compet_reten_cnt_7days, sum(reten_cnt_30days) as compet_reten_cnt_30days from mt_ads.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${compet_appname} and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, region, country, compet_appname) compet full join ( select logymd, region, country, sum(compet_act_cnt) as mlbb_act_cnt, sum(compet_day_login_duration) as mlbb_day_login_duration, sum(reten_cnt_2days) as mlbb_reten_cnt_2days, sum(reten_cnt_7days) as mlbb_reten_cnt_7days, sum(reten_cnt_30days) as mlbb_reten_cnt_30days from mt_ads.ads_mlbb_competitor_account_di a left outer join ( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and compet_appname = '大盘' and ${player_type} and ${country} and ${region} and ${battle_level_range} and ${day_last_bigranklvl} group by logymd, region, country) mlbb on compet.logymd = mlbb.logymd and compet.region = mlbb.region and compet.country = mlbb.country) AS T1 group by ${DYNAMIC_GROUPBY_DIMS}",
    "wide_table": "mt_ads.ads_mlbb_competitor_account_di",
    "fact_tables": [
      "mt_ads.ads_mlbb_competitor_account_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_mlbb_competitor_account_di",
      "mt_dim.dim_country"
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
      "DYNAMIC_GROUPBY_DIMS",
      "compet_appname"
    ],
    "unused_variables": [
      "appname"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800005",
    "ds_schema": "ba",
    "set_name": "实时趋势图——收入",
    "set_type": "sql",
    "set_sql": "select logymd,point, country, region , sum(point_amt) as point_amt, sum(day_amt) as day_amt from (select granularity_type,date_type,appname,logymd,point,country,network,point_amt,day_amt from mt_ads_realtime.realtime_charge_test)  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country}  and ${region} group by logymd,point, country, region",
    "wide_table": "mt_ads_realtime.realtime_charge_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_test",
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
    "dataset_id": "800006",
    "ds_schema": "ba",
    "set_name": "实时分国家数据——收入",
    "set_type": "sql",
    "set_sql": "select logymd ${pushdown_dims}, max(day_amt) as day_amt from mt_ads_realtime.realtime_charge_test  a  left outer join ( select region, country_type ,definition_type , country_code from mt_dim.dim_country where ${definition_type} ) b on a.country = b.country_code where  point <= (SELECT if(${IS_USE_CURRENT_POINT} , floor((hour(CONVERT_TZ(now(), @@system_time_zone, '-08:00'))* 3600 + minute(CONVERT_TZ(now(),@@system_time_zone, '-08:00'))* 60 + second(CONVERT_TZ(now(), @@system_time_zone, '-08:00')))/ 300), 512)) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} group by logymd ${pushdown_dims}",
    "wide_table": "mt_ads_realtime.realtime_charge_test",
    "fact_tables": [
      "mt_ads_realtime.realtime_charge_test"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_realtime.realtime_charge_test",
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
    "dataset_id": "800007",
    "ds_schema": "ba",
    "set_name": "离线RogerPrimary数据集合",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from test.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from test.dim_country_new where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by date_range",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800008",
    "ds_schema": "ba",
    "set_name": "实时数据集",
    "set_type": "sql",
    "set_sql": "select * from mt_ads_realtime.realtime_online where ${logymd} limit 10",
    "wide_table": "mt_ads_realtime.realtime_online",
    "fact_tables": [
      "mt_ads_realtime.realtime_online"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads_realtime.realtime_online"
    ],
    "placeholders": [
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
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "granularity_type",
      "date_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800009",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, active_lable, age_group, active_cnt from mt_ads.ads_decismart_active_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where definition_type = '0') b on a.country = b.country_code where ${logymd} and appname = 'mlbb' and granularity_type = 'account' and date_type = 'daily' and age_group != -99999 and ${active_lable} and ${age_group} and ${country}",
    "wide_table": "mt_ads.ads_decismart_active_di",
    "fact_tables": [
      "mt_ads.ads_decismart_active_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_active_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "active_lable",
      "age_group",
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
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      }
    ],
    "unmatched_placeholders": [
      "active_lable",
      "age_group",
      "country"
    ],
    "unused_variables": [
      "granularity_type",
      "date_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800010",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试1",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, active_lable, age_group, active_cnt from mt_ads.ads_decismart_active_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where definition_type = '0') b on a.country = b.country_code where ${logymd} and ${country} and appname = 'mlbb' and granularity_type = 'account' and date_type = 'daily' and age_group != -99999",
    "wide_table": "mt_ads.ads_decismart_active_di",
    "fact_tables": [
      "mt_ads.ads_decismart_active_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_active_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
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
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [
      "granularity_type",
      "date_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800011",
    "ds_schema": "ba",
    "set_name": "经分二级指标非cube数据",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, country, region, indicator_map from mt_ads_pre.ads_gamebi_roger_secondary_di_bak a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}",
    "wide_table": "mt_ads_pre.ads_gamebi_roger_secondary_di_bak",
    "fact_tables": [
      "mt_ads_pre.ads_gamebi_roger_secondary_di_bak"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_pre.ads_gamebi_roger_secondary_di_bak",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800012",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试-国家活跃标签",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, active_lable, sum(active_cnt) as active_cnt from mt_ads.ads_decismart_active_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by logymd, region, country, active_lable",
    "wide_table": "mt_ads.ads_decismart_active_di",
    "fact_tables": [
      "mt_ads.ads_decismart_active_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_active_di",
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
    "dataset_id": "800013",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试-国家年龄组",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, age_group, sum(active_cnt) as active_cnt from mt_ads.ads_decismart_active_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and age_group != -99999 and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by logymd, region, country, age_group",
    "wide_table": "mt_ads.ads_decismart_active_di",
    "fact_tables": [
      "mt_ads.ads_decismart_active_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_active_di",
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
    "dataset_id": "800014",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试-活跃标签年龄组",
    "set_type": "sql",
    "set_sql": "select logymd, active_lable, age_group, sum(active_cnt) as active_cnt from mt_ads.ads_decismart_active_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where definition_type = '0') b on a.country = b.country_code where ${logymd} and appname = 'mlbb' and granularity_type = 'account' and date_type = 'daily' and ${active_lable} and age_group != -99999 and ${country} group by logymd, active_lable, age_group",
    "wide_table": "mt_ads.ads_decismart_active_di",
    "fact_tables": [
      "mt_ads.ads_decismart_active_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_active_di",
      "mt_dim.dim_country"
    ],
    "placeholders": [
      "logymd",
      "active_lable",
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
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      }
    ],
    "unmatched_placeholders": [
      "active_lable"
    ],
    "unused_variables": [
      "granularity_type",
      "date_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800015",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试-活跃用户",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(user_cnt) user_cnt from( select date_range, 'recurring_cnt_30days' as user_type, recurring_cnt_30days as user_cnt, country, appname, network_group, granularity_type, date_type, logymd from mt_ads.ads_gamebi_roger_primary_di union all select date_range, 'new_active_cnt' as user_type, new_active_cnt as user_cnt, country, appname, network_group, granularity_type, date_type, logymd from mt_ads.ads_gamebi_roger_primary_di union all select date_range, 'non_recurring_cnt_30days' as user_type, active_cnt-new_active_cnt-recurring_cnt_30days as user_cnt, country, appname, network_group, granularity_type, date_type, logymd from mt_ads.ads_gamebi_roger_primary_di) a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by date_range ${pushdown_dims}",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800016",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试-国家波动贡献度绝对值gt10",
    "set_type": "sql",
    "set_sql": "select logymd, b.region as region, a.country as country, sum(register_cnt) as register_cnt, sum(active_cnt) as active_cnt, sum(pay_amt) as pay_amt, sum(recurring_cnt_30days) as recurring_cnt_30days from test.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${region} and ${country} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by logymd, region, country",
    "wide_table": "test.ads_gamebi_roger_primary_di",
    "fact_tables": [
      "test.ads_gamebi_roger_primary_di"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "test.ads_gamebi_roger_primary_di",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800017",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试-纯净非纯净用户",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(user_cnt) user_cnt from( select date_range, 'pure_register_cnt' as user_type, pure_register_cnt as user_cnt, country, appname, granularity_type, date_type, logymd, network_group from mt_ads.ads_gamebi_roger_primary_di union all select date_range, 'non_pure_register_cnt' as user_type, register_cnt-pure_register_cnt as user_cnt, country, appname, granularity_type, date_type, logymd, network_group from mt_ads.ads_gamebi_roger_primary_di) a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by date_range ${pushdown_dims}",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800018",
    "ds_schema": "ba",
    "set_name": "DAU智能归因测试-自然新增广告新增用户",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(user_cnt) user_cnt from( select date_range, 'natural_register_cnt' as user_type, if(network_group = 1, register_cnt, null) as user_cnt, country, appname, granularity_type, date_type, logymd, network_group from mt_ads.ads_gamebi_roger_primary_di union all select date_range, 'non_natural_register_cnt' as user_type, if(network_group = 2, register_cnt, null) as user_cnt, country, appname, granularity_type, date_type, logymd, network_group from mt_ads.ads_gamebi_roger_primary_di) a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by date_range ${pushdown_dims}",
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "800019",
    "ds_schema": "ba",
    "set_name": "用户留存ltv数据集(AI)",
    "set_type": "sql",
    "set_sql": "select logymd, sum(register_reten_cnt[1]) as register_reten_cnt, sum(register_charge_amt[30]) as register_charge_day30, sum(register_charge_amt[31]) as register_charge_day60, sum(register_charge_amt[32]) as register_charge_day90, sum(register_charge_amt[33]) as register_charge_day180, sum(pure_reten_cnt[1]) as pure_reten_day1, sum(pure_reten_cnt[2]) as pure_reten_day2, sum(pure_reten_cnt[7]) as pure_reten_day7, sum(pure_reten_cnt[30]) as pure_reten_day30, sum(if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1])) as pure_reten_cnt_2_total, sum(if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1])) as pure_reten_cnt_7_total, sum(if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1])) as pure_reten_cnt_14_total, sum(if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1])) as pure_reten_cnt_30_total, sum(old_reten_cnt[1]) as old_reten_day1, sum(old_reten_cnt[2]) as old_reten_day2, sum(old_reten_cnt[7]) as old_reten_day7, sum(old_reten_cnt[30]) as old_reten_day30, sum(if(old_reten_cnt[2] is null, 0, old_reten_cnt[1])) as old_reten_cnt_2_total, sum(if(old_reten_cnt[7] is null, 0, old_reten_cnt[1])) as old_reten_cnt_7_total, sum(if(old_reten_cnt[30] is null, 0, old_reten_cnt[1])) as old_reten_cnt_30_total, sum(active_reten_cnt[1]) as active_reten_day1, sum(active_reten_cnt[2]) as active_reten_day2, sum(active_reten_cnt[7]) as active_reten_day7, sum(active_reten_cnt[30]) as active_reten_day30, sum(if(active_reten_cnt[2] is null, 0, active_reten_cnt[1])) as active_reten_cnt_2_total, sum(if(active_reten_cnt[7] is null, 0, active_reten_cnt[1])) as active_reten_cnt_7_total, sum(if(active_reten_cnt[30] is null, 0, active_reten_cnt[1])) as active_reten_cnt_30_total, sum(recurring_reten_cnt[1]) as recurring_reten_day1, sum(recurring_reten_cnt[2]) as recurring_reten_day2, sum(recurring_reten_cnt[7]) as recurring_reten_day7, sum(recurring_reten_cnt[30]) as recurring_reten_day30, sum(if(recurring_reten_cnt[2] is null, 0, recurring_reten_cnt[1])) as recurring_reten_cnt_2_total, sum(if(recurring_reten_cnt[7] is null, 0, recurring_reten_cnt[1])) as recurring_reten_cnt_7_total, sum(if(recurring_reten_cnt[30] is null, 0, recurring_reten_cnt[1])) as recurring_reten_cnt_30_total from mt_ads.ads_decismart_reten_ltv_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} group by logymd ",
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
    "dataset_id": "900000",
    "ds_schema": "ba",
    "set_name": "离线数据集-新增留存ltv_pre临时",
    "set_type": "sql",
    "set_sql": "select logymd, region, country, os, channel, install_label, network_group, new_type, register_reten_cnt[1] as register_cnt, if(register_reten_cnt[2] is null, 0, register_reten_cnt[1]) as register_reten_cnt_2_total, if(register_reten_cnt[7] is null, 0, register_reten_cnt[1]) as register_reten_cnt_7_total, if(register_reten_cnt[14] is null, 0, register_reten_cnt[1]) as register_reten_cnt_14_total, if(register_reten_cnt[30] is null, 0, register_reten_cnt[1]) as register_reten_cnt_30_total, register_reten_cnt[2] as register_reten_cnt_2, register_reten_cnt[7] as register_reten_cnt_7, register_reten_cnt[14] as register_reten_cnt_14, register_reten_cnt[30] as register_reten_cnt_30, if(pure_reten_cnt[2] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_2_total, if(pure_reten_cnt[7] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_7_total, if(pure_reten_cnt[14] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_14_total, if(pure_reten_cnt[30] is null, 0, pure_reten_cnt[1]) as pure_reten_cnt_30_total, pure_reten_cnt[2] as pure_reten_cnt_2, pure_reten_cnt[7] as pure_reten_cnt_7, pure_reten_cnt[14] as pure_reten_cnt_14, pure_reten_cnt[30] as pure_reten_cnt_30, if(register_charge_amt[2] is null, 0, register_reten_cnt[1]) as register_charge_amt_2_total, if(register_charge_amt[7] is null, 0, register_reten_cnt[1]) as register_charge_amt_7_total, if(register_charge_amt[30] is null, 0, register_reten_cnt[1]) as register_charge_amt_30_total, register_charge_amt[2] as register_charge_amt_2, register_charge_amt[7] as register_charge_amt_7, register_charge_amt[30] as register_charge_amt_30 from mt_ads_pre.ads_decismart_reten_ltv_df a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where dt =( select max(dt) from mt_ads_pre.ads_decismart_reten_ltv_df where ${appname}) and ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel}",
    "wide_table": "mt_ads_pre.ads_decismart_reten_ltv_df",
    "fact_tables": [
      "mt_ads_pre.ads_decismart_reten_ltv_df"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads_pre.ads_decismart_reten_ltv_df",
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
    "dataset_id": "900001",
    "ds_schema": "ba",
    "set_name": "自定义数据集离线RogerPrimary数据集合pre",
    "set_type": "sql",
    "set_sql": "select date_range as date_range ${pushdown_dims}, sum(register_cnt_total) as register_cnt_total from mt_ads_pre.ads_gamebi_roger_primary_di a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${network_group} and ${new_type} and ${install_label} and ${os} and ${channel} group by date_range ${pushdown_dims}",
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
    "dataset_id": "900015",
    "ds_schema": "ba",
    "set_name": "体验概览-关联指标分析-英雄出场率禁率胜率COPY",
    "set_type": "sql",
    "set_sql": "select logymd, heroid, day_hero_app_cnt_total, day_hero_ban_cnt_total, day_hero_app_cnt, day_hero_ban_cnt, day_hero_win_cnt from( select date_range as logymd, array_sum(day_hero_app_cnt_array) as day_hero_app_cnt_total, array_sum(day_hero_ban_cnt_array) as day_hero_ban_cnt_total, ${qffm_heroid_x} from mt_ads.ads_decismart_country_social_battle_exp_di_tmp a left outer join( select region, country_type , definition_type , country_code from mt_dim.dim_country where ${definition_type}) b on a.country = b.country_code where ${logymd} and logymd >= '2024-01-01' and ${appname} and granularity_type = 'role' and ${date_type} and ${country} and zone = 1 and ${region} and ${pvptype} and ${big_ranklevel}) res, unnest(heroid_arr, day_hero_app_cnt_array, day_hero_ban_cnt_array, day_hero_win_cnt_array) as t1(heroid, day_hero_app_cnt, day_hero_ban_cnt, day_hero_win_cnt) where ${heroid}",
    "wide_table": "mt_ads.ads_decismart_country_social_battle_exp_di_tmp",
    "fact_tables": [
      "mt_ads.ads_decismart_country_social_battle_exp_di_tmp"
    ],
    "dim_tables": [
      "mt_dim.dim_country"
    ],
    "tables": [
      "mt_ads.ads_decismart_country_social_battle_exp_di_tmp",
      "mt_dim.dim_country"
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
        "variableName": "granularity_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date_type"
      },
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "country"
      },
      {
        "values": null,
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
      "qffm_heroid_x",
      "pvptype",
      "big_ranklevel",
      "heroid"
    ],
    "unused_variables": [
      "granularity_type",
      "user_type"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "900017",
    "ds_schema": "ba",
    "set_name": "经分二级指标cube数据",
    "set_type": "sql",
    "set_sql": "select date_range as logymd, region, country, indicator_map from mt_ads.ads_gamebi_roger_secondary_cube_di_new where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${definition_type} and ${grouping_name}",
    "wide_table": "mt_ads.ads_gamebi_roger_secondary_cube_di_new",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_secondary_cube_di_new"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_secondary_cube_di_new"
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
    "used_by_metrics": 0
  },
  {
    "dataset_id": "900018",
    "ds_schema": "ba",
    "set_name": "离线Roger指标卡数据集-分区域",
    "set_type": "sql",
    "set_sql": " select  logymd, region, country, pcu, acu from mt_ads.ads_gamebi_roger_primary_cube_di_new   where ${logymd} and ${appname} and ${granularity_type} and ${date_type} and ${country} and ${region} and ${definition_type} and ${grouping_name}",
    "wide_table": "mt_ads.ads_gamebi_roger_primary_cube_di_new",
    "fact_tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di_new"
    ],
    "dim_tables": [],
    "tables": [
      "mt_ads.ads_gamebi_roger_primary_cube_di_new"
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
        "valueBind": "qf_ignore",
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
      "channel",
      "sub_channel"
    ],
    "used_by_metrics": 0
  },
  {
    "dataset_id": "900019",
    "ds_schema": "ba",
    "set_name": "事件信息配置AI调用",
    "set_type": "sql",
    "set_sql": "select * from  mt_dim.dim_calendar_event_df where  dt = (select max(dt) from mt_dim.dim_calendar_event_df) and ${date}",
    "wide_table": null,
    "fact_tables": [],
    "dim_tables": [
      "mt_dim.dim_calendar_event_df"
    ],
    "tables": [
      "mt_dim.dim_calendar_event_df"
    ],
    "placeholders": [
      "date"
    ],
    "variables": [
      {
        "values": null,
        "operator": null,
        "valueBind": "qf",
        "variableName": "date"
      }
    ],
    "unmatched_placeholders": [],
    "unused_variables": [],
    "used_by_metrics": 0
  }
]