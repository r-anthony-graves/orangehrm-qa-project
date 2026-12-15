# OrangeHRM database schema (OrangeHRM_db)

171 tables, 172 foreign key columns. Structure only, no row data.
Areas are grouped by table name, so a few tables may sit in a neighbouring area.
Relationship diagrams per area: [er-diagram.md](er-diagram.md).

## System and configuration (42)

### abstract_display_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| report_group_id | bigint(20) | NO |  |  |
| name | varchar(255) | NO |  |  |
| label | varchar(255) | NO |  |  |
| field_alias | varchar(255) | YES |  |  |
| is_sortable | varchar(10) | NO |  |  |
| sort_order | varchar(255) | YES |  |  |
| sort_field | varchar(255) | YES |  |  |
| element_type | varchar(255) | NO |  |  |
| element_property | text | NO |  |  |
| width | varchar(255) | NO |  |  |
| is_exportable | varchar(10) | YES |  |  |
| text_alignment_style | varchar(20) | YES |  |  |
| is_value_list | tinyint(1) | NO |  |  |
| display_field_group_id | bigint(20) unsigned | YES |  |  |
| default_value | varchar(255) | YES |  |  |
| is_encrypted | tinyint(1) | NO |  |  |
| is_meta | tinyint(1) | NO |  |  |

### hs_hr_config

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| name | varchar(100) | NO | PRI |  |
| value | text | NO |  |  |

### hs_hr_district

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| district_code | varchar(13) | NO | PRI |  |
| district_name | varchar(50) | YES |  |  |
| province_code | varchar(13) | YES |  |  |

### hs_hr_unique_id

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| last_id | int(10) unsigned | NO |  |  |
| table_name | varchar(50) | NO | MUL |  |
| field_name | varchar(50) | NO |  |  |

### ohrm_composite_display_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| composite_display_field_id | bigint(20) | NO | PRI |  |
| report_group_id | bigint(20) | NO | MUL | ohrm_report_group.report_group_id |
| name | varchar(1000) | NO |  |  |
| label | varchar(255) | NO |  |  |
| field_alias | varchar(255) | YES |  |  |
| is_sortable | varchar(10) | NO |  |  |
| sort_order | varchar(255) | YES |  |  |
| sort_field | varchar(255) | YES |  |  |
| element_type | varchar(255) | NO |  |  |
| element_property | varchar(1000) | NO |  |  |
| width | varchar(255) | NO |  |  |
| is_exportable | varchar(10) | YES |  |  |
| text_alignment_style | varchar(20) | YES |  |  |
| is_value_list | tinyint(1) | NO |  |  |
| display_field_group_id | int(10) unsigned | YES | MUL | ohrm_display_field_group.id |
| default_value | varchar(255) | YES |  |  |
| is_encrypted | tinyint(1) | NO |  |  |
| is_meta | tinyint(1) | NO |  |  |

### ohrm_display_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| display_field_id | bigint(20) | NO | PRI |  |
| report_group_id | bigint(20) | NO | MUL | ohrm_report_group.report_group_id |
| name | varchar(255) | NO |  |  |
| label | varchar(255) | NO |  |  |
| field_alias | varchar(255) | YES |  |  |
| is_sortable | varchar(10) | NO |  |  |
| sort_order | varchar(255) | YES |  |  |
| sort_field | varchar(255) | YES |  |  |
| element_type | varchar(255) | NO |  |  |
| element_property | varchar(1000) | NO |  |  |
| width | varchar(255) | NO |  |  |
| is_exportable | varchar(10) | YES |  |  |
| text_alignment_style | varchar(20) | YES |  |  |
| is_value_list | tinyint(1) | NO |  |  |
| display_field_group_id | int(10) unsigned | YES | MUL | ohrm_display_field_group.id |
| default_value | varchar(255) | YES |  |  |
| is_encrypted | tinyint(1) | NO |  |  |
| is_meta | tinyint(1) | NO |  |  |
| class_name | varchar(255) | YES |  |  |

### ohrm_display_field_group

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| report_group_id | bigint(20) | NO | MUL | ohrm_report_group.report_group_id |
| name | varchar(255) | NO |  |  |
| is_list | tinyint(1) | NO |  |  |

### ohrm_email

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| name | varchar(100) | NO | UNI |  |

### ohrm_email_configuration

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) | NO | PRI |  |
| mail_type | varchar(50) | YES |  |  |
| sent_as | varchar(250) | NO |  |  |
| smtp_host | varchar(250) | YES |  |  |
| smtp_port | int(10) | YES |  |  |
| smtp_username | varchar(250) | YES |  |  |
| smtp_password | varchar(512) | YES |  |  |
| smtp_auth_type | varchar(50) | YES |  |  |
| smtp_security_type | varchar(50) | YES |  |  |

### ohrm_email_notification

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| name | varchar(100) | NO |  |  |
| is_enable | int(6) | NO |  |  |

### ohrm_email_processor

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| email_id | int(6) | NO | MUL | ohrm_email.id |
| class_name | varchar(100) | YES |  |  |

### ohrm_email_subscriber

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| notification_id | int(6) | NO | MUL | ohrm_email_notification.id |
| name | varchar(100) | NO |  |  |
| email | varchar(100) | NO |  |  |

### ohrm_filter_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| filter_field_id | bigint(20) | NO | PRI |  |
| report_group_id | bigint(20) | NO | MUL | ohrm_report_group.report_group_id |
| name | varchar(255) | NO |  |  |
| where_clause_part | mediumtext | NO |  |  |
| filter_field_widget | varchar(255) | YES |  |  |
| condition_no | int(20) | NO |  |  |
| required | varchar(10) | YES |  |  |
| class_name | varchar(255) | YES |  |  |

### ohrm_group_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| group_field_id | bigint(20) | NO | PRI |  |
| name | varchar(255) | NO |  |  |
| group_by_clause | mediumtext | NO |  |  |
| group_field_widget | varchar(255) | YES |  |  |

### ohrm_home_page

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| user_role_id | int(11) | NO | MUL | ohrm_user_role.id |
| action | varchar(255) | YES |  |  |
| enable_class | varchar(100) | YES |  |  |
| priority | int(11) | NO |  |  |

### ohrm_i18n_error

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| name | varchar(255) | NO | PRI |  |
| message | varchar(255) | NO |  |  |

### ohrm_i18n_group

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(255) | NO |  |  |
| title | varchar(255) | YES |  |  |

### ohrm_i18n_import_error

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| lang_string_id | int(11) | NO | MUL | ohrm_i18n_lang_string.id |
| language_id | int(11) | NO | MUL | ohrm_i18n_language.id |
| error_name | varchar(255) | NO | MUL | ohrm_i18n_error.name |
| imported_by | int(11) | NO | MUL | hs_hr_employee.emp_number |

### ohrm_i18n_lang_string

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| unit_id | varchar(255) | NO |  |  |
| group_id | int(11) | YES | MUL | ohrm_i18n_group.id |
| value | longtext | NO |  |  |
| note | longtext | YES |  |  |
| version | varchar(20) | YES |  |  |

### ohrm_i18n_translate

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| lang_string_id | int(11) | YES | MUL | ohrm_i18n_lang_string.id |
| language_id | int(11) | YES | MUL | ohrm_i18n_language.id |
| value | longtext | YES |  |  |
| customized | smallint(5) unsigned | NO |  |  |
| version | varchar(20) | YES |  |  |
| modified_at | datetime | YES |  |  |

### ohrm_mail_queue

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| to_list | longtext | NO |  |  |
| cc_list | longtext | YES |  |  |
| bcc_list | longtext | YES |  |  |
| subject | varchar(1000) | YES |  |  |
| body | longtext | NO |  |  |
| created_at | datetime | NO |  |  |
| sent_at | datetime | YES |  |  |
| status | varchar(12) | YES |  |  |
| content_type | varchar(20) | YES |  |  |

### ohrm_menu_item

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| menu_title | varchar(255) | NO |  |  |
| screen_id | int(11) | YES | MUL | ohrm_screen.id |
| parent_id | int(11) | YES |  |  |
| level | tinyint(4) | NO |  |  |
| order_hint | int(11) | NO |  |  |
| status | tinyint(4) | NO |  |  |
| additional_params | longtext | YES |  |  |

### ohrm_migration_log

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| version | varchar(10) | NO |  |  |
| db_version | varchar(255) | NO |  |  |
| php_version | varchar(255) | NO |  |  |
| started_at | datetime | NO |  |  |
| finished_at | datetime | YES |  |  |

### ohrm_module

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(120) | YES |  |  |
| status | tinyint(4) | YES |  |  |
| display_name | varchar(120) | NO |  |  |

### ohrm_module_default_page

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| module_id | int(11) | NO | MUL | ohrm_module.id |
| user_role_id | int(11) | NO | MUL | ohrm_user_role.id |
| action | varchar(255) | YES |  |  |
| enable_class | varchar(100) | YES |  |  |
| priority | int(11) | NO |  |  |

### ohrm_plugin

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(100) | NO | MUL |  |
| version | varchar(32) | YES |  |  |

### ohrm_registration_event_queue

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| event_type | int(11) | NO |  |  |
| published | smallint(5) unsigned | NO |  |  |
| event_time | datetime | YES |  |  |
| publish_time | datetime | YES |  |  |
| data | longtext | YES |  |  |

### ohrm_report

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| report_id | bigint(20) | NO | PRI |  |
| name | varchar(255) | NO |  |  |
| report_group_id | bigint(20) | NO | MUL | ohrm_report_group.report_group_id |
| use_filter_field | tinyint(1) | NO |  |  |
| type | varchar(255) | YES |  |  |

### ohrm_report_group

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| report_group_id | bigint(20) | NO | PRI |  |
| name | varchar(255) | NO |  |  |
| core_sql | mediumtext | NO |  |  |

### ohrm_selected_composite_display_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| composite_display_field_id | bigint(20) | NO | PRI | ohrm_composite_display_field.composite_display_field_id |
| report_id | bigint(20) | NO | PRI | ohrm_report.report_id |

### ohrm_selected_display_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| display_field_id | bigint(20) | NO | PRI | ohrm_display_field.display_field_id |
| report_id | bigint(20) | NO | PRI | ohrm_report.report_id |

### ohrm_selected_display_field_group

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| report_id | bigint(20) | NO | MUL | ohrm_report.report_id |
| display_field_group_id | int(10) unsigned | NO | MUL | ohrm_display_field_group.id |

### ohrm_selected_filter_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| report_id | bigint(20) | NO | PRI | ohrm_report.report_id |
| filter_field_id | bigint(20) | NO | PRI | ohrm_filter_field.filter_field_id |
| filter_field_order | bigint(20) | NO |  |  |
| value1 | varchar(255) | YES |  |  |
| value2 | varchar(255) | YES |  |  |
| where_condition | varchar(255) | YES |  |  |
| type | varchar(255) | NO |  |  |

### ohrm_selected_group_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| group_field_id | bigint(20) | NO | PRI | ohrm_group_field.group_field_id |
| summary_display_field_id | bigint(20) | NO | PRI | ohrm_summary_display_field.summary_display_field_id |
| report_id | bigint(20) | NO | PRI | ohrm_report.report_id |

### ohrm_summary_display_field

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| summary_display_field_id | bigint(20) | NO | PRI |  |
| function | varchar(1000) | NO |  |  |
| label | varchar(255) | NO |  |  |
| field_alias | varchar(255) | YES |  |  |
| is_sortable | varchar(10) | NO |  |  |
| sort_order | varchar(255) | YES |  |  |
| sort_field | varchar(255) | YES |  |  |
| element_type | varchar(255) | NO |  |  |
| element_property | varchar(1000) | NO |  |  |
| width | varchar(255) | NO |  |  |
| is_exportable | varchar(10) | YES |  |  |
| text_alignment_style | varchar(20) | YES |  |  |
| is_value_list | tinyint(1) | NO |  |  |
| display_field_group_id | int(10) unsigned | YES | MUL | ohrm_display_field_group.id |
| default_value | varchar(255) | YES |  |  |

### ohrm_task_scheduler_log

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| started_at | datetime | NO |  |  |
| finished_at | datetime | YES |  |  |
| command | varchar(255) | NO |  |  |
| input | longtext | YES |  |  |
| status | int(11) | NO |  |  |

### ohrm_theme

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| theme_id | int(11) | NO | PRI |  |
| theme_name | varchar(100) | YES |  |  |
| client_logo | longblob | YES |  |  |
| variables | longtext | YES |  |  |
| login_banner | longblob | YES |  |  |
| show_social_media_icons | tinyint(1) | NO |  |  |
| client_banner | longblob | YES |  |  |
| client_logo_filename | varchar(100) | YES |  |  |
| client_logo_file_type | varchar(100) | YES |  |  |
| client_logo_file_size | int(11) | YES |  |  |
| client_banner_filename | varchar(100) | YES |  |  |
| client_banner_file_type | varchar(100) | YES |  |  |
| client_banner_file_size | int(11) | YES |  |  |
| login_banner_filename | varchar(100) | YES |  |  |
| login_banner_file_type | varchar(100) | YES |  |  |
| login_banner_file_size | int(11) | YES |  |  |

### ohrm_upgrade_history

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) | NO | PRI |  |
| start_version | varchar(30) | YES |  |  |
| end_version | varchar(30) | YES |  |  |
| start_increment | int(11) | NO |  |  |
| end_increment | int(11) | NO |  |  |
| upgraded_date | datetime | YES |  |  |

### ohrm_workflow_state_machine

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| workflow | varchar(255) | NO |  |  |
| state | varchar(255) | NO |  |  |
| role | varchar(255) | NO |  |  |
| action | varchar(255) | NO |  |  |
| resulting_state | varchar(255) | NO |  |  |
| roles_to_notify | text | YES |  |  |
| priority | int(11) | NO |  |  |

### ohrm_workspace_notification_log

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| registration_id | int(11) | YES | MUL | ohrm_workspace_notification_registration.id |
| event_type | varchar(32) | NO |  |  |
| event_date | date | NO |  |  |
| status | varchar(20) | NO |  |  |
| recipient_count | int(11) | NO |  |  |
| error_message | longtext | YES |  |  |
| created_at | datetime | YES |  |  |

### ohrm_workspace_notification_registration

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| provider | varchar(20) | NO |  |  |
| event_type | varchar(32) | NO |  |  |
| webhook_url | longtext | NO |  |  |
| channel_label | varchar(100) | YES |  |  |
| timezone | varchar(64) | NO |  |  |
| daily_send_time | varchar(5) | NO |  |  |
| is_active | tinyint(1) | NO |  |  |
| created_at | datetime | YES |  |  |
| updated_at | datetime | YES |  |  |

### ohrm_ws_consumer

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| app_id | int(10) unsigned | NO | PRI |  |
| app_token | varchar(10) | NO |  |  |
| app_name | varchar(50) | YES |  |  |
| status | tinyint(4) | NO |  |  |

## Employee (PIM) (30)

### hs_hr_custom_fields

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| field_num | int(11) | NO | PRI |  |
| name | varchar(250) | NO |  |  |
| type | int(11) | NO |  |  |
| screen | varchar(100) | YES | MUL |  |
| extra_data | varchar(250) | YES |  |  |

### hs_hr_employee

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(11) | NO | PRI |  |
| employee_id | varchar(50) | YES |  |  |
| emp_lastname | varchar(100) | NO |  |  |
| emp_firstname | varchar(100) | NO |  |  |
| emp_middle_name | varchar(100) | NO |  |  |
| emp_nick_name | varchar(100) | YES |  |  |
| emp_smoker | smallint(6) | YES |  |  |
| ethnic_race_code | varchar(13) | YES |  |  |
| emp_birthday | date | YES |  |  |
| nation_code | int(4) | YES | MUL | ohrm_nationality.id |
| emp_gender | smallint(6) | YES |  |  |
| emp_marital_status | varchar(20) | YES |  |  |
| emp_ssn_num | varchar(512) | YES |  |  |
| emp_sin_num | varchar(100) | YES |  |  |
| emp_other_id | varchar(100) | YES |  |  |
| emp_dri_lice_num | varchar(100) | YES |  |  |
| emp_dri_lice_exp_date | date | YES |  |  |
| emp_military_service | varchar(100) | YES |  |  |
| emp_status | int(13) | YES | MUL | ohrm_employment_status.id |
| job_title_code | int(7) | YES | MUL | ohrm_job_title.id |
| eeo_cat_code | int(11) | YES | MUL | ohrm_job_category.id |
| work_station | int(6) | YES | MUL | ohrm_subunit.id |
| emp_street1 | varchar(100) | YES |  |  |
| emp_street2 | varchar(100) | YES |  |  |
| city_code | varchar(100) | YES |  |  |
| coun_code | varchar(100) | YES |  |  |
| provin_code | varchar(100) | YES |  |  |
| emp_zipcode | varchar(20) | YES |  |  |
| emp_hm_telephone | varchar(50) | YES |  |  |
| emp_mobile | varchar(50) | YES |  |  |
| emp_work_telephone | varchar(50) | YES |  |  |
| emp_work_email | varchar(50) | YES |  |  |
| sal_grd_code | varchar(13) | YES |  |  |
| joined_date | date | YES |  |  |
| emp_oth_email | varchar(50) | YES |  |  |
| termination_id | int(4) | YES | MUL | ohrm_emp_termination.id |
| custom1 | varchar(250) | YES |  |  |
| custom2 | varchar(250) | YES |  |  |
| custom3 | varchar(250) | YES |  |  |
| custom4 | varchar(250) | YES |  |  |
| custom5 | varchar(250) | YES |  |  |
| custom6 | varchar(250) | YES |  |  |
| custom7 | varchar(250) | YES |  |  |
| custom8 | varchar(250) | YES |  |  |
| custom9 | varchar(250) | YES |  |  |
| custom10 | varchar(250) | YES |  |  |
| purged_at | datetime | YES |  |  |

### hs_hr_emp_attachment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| eattach_id | int(11) | NO | PRI |  |
| eattach_desc | varchar(200) | YES |  |  |
| eattach_filename | varchar(100) | YES |  |  |
| eattach_size | int(11) | YES |  |  |
| eattach_attachment | mediumblob | YES |  |  |
| eattach_type | varchar(200) | YES |  |  |
| screen | varchar(100) | YES | MUL |  |
| attached_by | int(11) | YES |  |  |
| attached_by_name | varchar(200) | YES |  |  |
| attached_time | timestamp | YES |  |  |

### hs_hr_emp_basicsalary

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| emp_number | int(7) | NO | MUL | hs_hr_employee.emp_number |
| sal_grd_code | int(11) | YES | MUL | ohrm_pay_grade.id |
| currency_id | varchar(3) | NO | MUL | hs_hr_currency_type.currency_id |
| ebsal_basic_salary | varchar(512) | YES |  |  |
| payperiod_code | varchar(13) | YES | MUL | hs_hr_payperiod.payperiod_code |
| salary_component | varchar(100) | YES |  |  |
| comments | varchar(255) | YES |  |  |

### hs_hr_emp_children

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| ec_seqno | decimal(2,0) | NO | PRI |  |
| ec_name | varchar(100) | YES |  |  |
| ec_date_of_birth | date | YES |  |  |

### hs_hr_emp_contract_extend

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| econ_extend_id | decimal(10,0) | NO | PRI |  |
| econ_extend_start_date | datetime | YES |  |  |
| econ_extend_end_date | datetime | YES |  |  |

### hs_hr_emp_dependents

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| ed_seqno | decimal(2,0) | NO | PRI |  |
| ed_name | varchar(100) | YES |  |  |
| ed_relationship_type | enum('child','other') | YES |  |  |
| ed_relationship | varchar(100) | YES |  |  |
| ed_date_of_birth | date | YES |  |  |

### hs_hr_emp_directdebit

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| salary_id | int(11) | NO | MUL | hs_hr_emp_basicsalary.id |
| dd_routing_num | int(9) | NO |  |  |
| dd_account | varchar(100) | NO |  |  |
| dd_amount | decimal(11,2) | NO |  |  |
| dd_account_type | varchar(20) | NO |  |  |
| dd_transaction_type | varchar(20) | NO |  |  |

### hs_hr_emp_emergency_contacts

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| eec_seqno | decimal(2,0) | NO | PRI |  |
| eec_name | varchar(100) | YES |  |  |
| eec_relationship | varchar(100) | YES |  |  |
| eec_home_no | varchar(100) | YES |  |  |
| eec_mobile_no | varchar(100) | YES |  |  |
| eec_office_no | varchar(100) | YES |  |  |

### hs_hr_emp_history_of_ealier_pos

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| emp_seqno | decimal(2,0) | NO | PRI |  |
| ehoep_job_title | varchar(100) | YES |  |  |
| ehoep_years | varchar(100) | YES |  |  |

### hs_hr_emp_language

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| lang_id | int(11) | NO | PRI | ohrm_language.id |
| fluency | smallint(6) | NO | PRI |  |
| competency | smallint(6) | YES |  |  |
| comments | varchar(100) | YES |  |  |

### hs_hr_emp_locations

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(11) | NO | PRI | hs_hr_employee.emp_number |
| location_id | int(11) | NO | PRI | ohrm_location.id |

### hs_hr_emp_member_detail

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO |  |  |
| membship_code | int(6) | NO | MUL |  |
| ememb_subscript_ownership | varchar(20) | YES |  |  |
| ememb_subscript_amount | decimal(15,2) | YES |  |  |
| ememb_subs_currency | varchar(20) | YES |  |  |
| ememb_commence_date | date | YES |  |  |
| ememb_renewal_date | date | YES |  |  |
| id | int(11) | NO | PRI |  |

### hs_hr_emp_passport

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| ep_seqno | decimal(2,0) | NO | PRI |  |
| ep_passport_num | varchar(100) | NO |  |  |
| ep_passportissueddate | datetime | YES |  |  |
| ep_passportexpiredate | datetime | YES |  |  |
| ep_comments | varchar(255) | YES |  |  |
| ep_passport_type_flg | smallint(6) | YES |  |  |
| ep_i9_status | varchar(100) | YES |  |  |
| ep_i9_review_date | date | YES |  |  |
| cou_code | varchar(6) | YES |  |  |

### hs_hr_emp_picture

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| epic_picture | mediumblob | YES |  |  |
| epic_filename | varchar(100) | YES |  |  |
| epic_type | varchar(50) | YES |  |  |
| epic_file_size | varchar(20) | YES |  |  |
| epic_file_width | varchar(20) | YES |  |  |
| epic_file_height | varchar(20) | YES |  |  |

### hs_hr_emp_reportto

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| erep_sup_emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| erep_sub_emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| erep_reporting_mode | int(7) | NO | PRI | ohrm_emp_reporting_method.reporting_method_id |

### hs_hr_emp_skill

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | MUL | hs_hr_employee.emp_number |
| skill_id | int(11) | NO | MUL | ohrm_skill.id |
| years_of_exp | decimal(2,0) | YES |  |  |
| comments | varchar(100) | NO |  |  |

### hs_hr_emp_us_tax

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| tax_federal_status | varchar(13) | YES |  |  |
| tax_federal_exceptions | int(2) | YES |  |  |
| tax_state | varchar(13) | YES |  |  |
| tax_state_status | varchar(13) | YES |  |  |
| tax_state_exceptions | int(2) | YES |  |  |
| tax_unemp_state | varchar(13) | YES |  |  |
| tax_work_state | varchar(13) | YES |  |  |

### hs_hr_emp_work_experience

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(7) | NO | PRI | hs_hr_employee.emp_number |
| eexp_seqno | decimal(10,0) | NO | PRI |  |
| eexp_employer | varchar(100) | YES |  |  |
| eexp_jobtit | varchar(120) | YES |  |  |
| eexp_from_date | datetime | YES |  |  |
| eexp_to_date | datetime | YES |  |  |
| eexp_comments | varchar(200) | YES |  |  |
| eexp_internal | int(1) | YES |  |  |

### hs_hr_jobtit_empstat

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| jobtit_code | int(7) | NO | PRI | ohrm_job_title.id |
| estat_code | int(13) | NO | PRI | ohrm_employment_status.id |

### ohrm_email_template

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| email_id | int(6) | NO | MUL | ohrm_email.id |
| locale | varchar(20) | YES |  |  |
| performer_role | varchar(50) | YES |  |  |
| recipient_role | varchar(50) | YES |  |  |
| subject | varchar(255) | YES |  |  |
| body | text | YES |  |  |

### ohrm_employee_event

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| event_id | int(11) | NO | PRI |  |
| employee_id | int(11) | NO |  |  |
| type | varchar(45) | NO |  |  |
| event | varchar(45) | NO |  |  |
| note | varchar(150) | NO |  |  |
| created_date | datetime | NO |  |  |
| created_by | varchar(45) | NO |  |  |

### ohrm_employee_subscription

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| employee_id | int(11) | NO |  |  |
| status | smallint(6) | NO |  |  |
| created_at | datetime | NO |  |  |

### ohrm_employee_work_shift

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| work_shift_id | int(11) | NO | PRI | ohrm_work_shift.id |
| emp_number | int(11) | NO | PRI | hs_hr_employee.emp_number |

### ohrm_employment_status

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(60) | NO |  |  |

### ohrm_emp_education

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| emp_number | int(11) | NO | MUL | hs_hr_employee.emp_number |
| education_id | int(11) | NO | MUL | ohrm_education.id |
| institute | varchar(100) | YES |  |  |
| major | varchar(100) | YES |  |  |
| year | decimal(4,0) | YES |  |  |
| score | varchar(25) | YES |  |  |
| start_date | date | YES |  |  |
| end_date | date | YES |  |  |

### ohrm_emp_license

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(11) | NO | PRI | hs_hr_employee.emp_number |
| license_id | int(11) | NO | PRI | ohrm_license.id |
| license_no | varchar(50) | YES |  |  |
| license_issued_date | date | YES |  |  |
| license_expiry_date | date | YES |  |  |

### ohrm_emp_reporting_method

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| reporting_method_id | int(7) | NO | PRI |  |
| reporting_method_name | varchar(100) | NO |  |  |

### ohrm_emp_termination

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(4) | NO | PRI |  |
| emp_number | int(4) | YES | MUL | hs_hr_employee.emp_number |
| reason_id | int(4) | YES | MUL | ohrm_emp_termination_reason.id |
| termination_date | date | NO |  |  |
| note | varchar(255) | YES |  |  |

### ohrm_emp_termination_reason

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(4) | NO | PRI |  |
| name | varchar(100) | YES |  |  |

## Authentication and access (26)

### ohrm_api_permission

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| module_id | int(11) | YES | MUL | ohrm_module.id |
| data_group_id | int(11) | YES | MUL | ohrm_data_group.id |
| api_name | varchar(255) | NO | UNI |  |

### ohrm_auth_provider_extra_details

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| provider_id | int(10) | NO | MUL | ohrm_openid_provider.id |
| provider_type | int(11) | YES |  |  |
| client_id | text | YES |  |  |
| client_secret | varchar(512) | YES |  |  |
| developer_key | text | YES |  |  |

### ohrm_data_group

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(255) | NO | UNI |  |
| description | varchar(255) | YES |  |  |
| can_read | tinyint(4) | YES |  |  |
| can_create | tinyint(4) | YES |  |  |
| can_update | tinyint(4) | YES |  |  |
| can_delete | tinyint(4) | YES |  |  |

### ohrm_enforce_password

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| user_id | int(11) | NO | MUL | ohrm_user.id |
| enforce_request_date | datetime | YES |  |  |
| reset_code | varchar(255) | NO | MUL |  |
| expired | tinyint(1) | NO |  |  |

### ohrm_ldap_sync_status

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| sync_started_at | datetime | NO |  |  |
| sync_finished_at | datetime | YES |  |  |
| synced_by | int(11) | YES | MUL | ohrm_user.id |
| sync_status | int(11) | NO |  |  |

### ohrm_login

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| user_id | bigint(20) | NO |  |  |
| user_name | varchar(255) | YES |  |  |
| user_role_name | text | NO |  |  |
| user_role_predefined | tinyint(1) | NO |  |  |
| login_time | timestamp | YES |  |  |

### ohrm_oauth2_access_token

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| access_token | varchar(255) | NO | UNI |  |
| client_id | bigint(20) | NO | MUL | ohrm_oauth2_client.id |
| user_id | int(11) | NO |  |  |
| expiry_date_time_utc | datetime | NO |  |  |
| revoked | tinyint(1) | NO |  |  |

### ohrm_oauth2_authorization_code

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| authorization_code | varchar(255) | NO | UNI |  |
| client_id | bigint(20) | NO | MUL | ohrm_oauth2_client.id |
| user_id | int(11) | NO |  |  |
| redirect_uri | varchar(2000) | NO |  |  |
| expiry_date_time_utc | datetime | NO |  |  |
| revoked | tinyint(1) | NO |  |  |

### ohrm_oauth2_client

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| name | varchar(255) | NO |  |  |
| client_id | varchar(255) | NO | UNI |  |
| client_secret | varchar(255) | YES |  |  |
| redirect_uri | varchar(2000) | NO |  |  |
| is_confidential | tinyint(1) | NO |  |  |
| enabled | tinyint(1) | NO |  |  |

### ohrm_oauth2_refresh_token

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| refresh_token | varchar(255) | NO | UNI |  |
| access_token | varchar(255) | NO | MUL | ohrm_oauth2_access_token.access_token |
| expiry_date_time_utc | datetime | NO |  |  |
| revoked | tinyint(1) | NO |  |  |

### ohrm_oauth_access_token

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| access_token | varchar(40) | NO | PRI |  |
| client_id | varchar(80) | NO |  |  |
| user_id | varchar(255) | YES |  |  |
| expires | timestamp | NO |  |  |
| scope | varchar(2000) | YES |  |  |

### ohrm_oauth_authorization_code

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| authorization_code | varchar(40) | NO | PRI |  |
| client_id | varchar(80) | NO |  |  |
| user_id | varchar(255) | YES |  |  |
| redirect_uri | varchar(2000) | NO |  |  |
| expires | timestamp | NO |  |  |
| scope | varchar(2000) | YES |  |  |

### ohrm_oauth_client

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| client_id | varchar(80) | NO | PRI |  |
| client_secret | varchar(80) | NO |  |  |
| redirect_uri | varchar(2000) | NO |  |  |
| grant_types | varchar(80) | YES |  |  |
| scope | varchar(4000) | YES |  |  |

### ohrm_oauth_refresh_token

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| refresh_token | varchar(40) | NO | PRI |  |
| client_id | varchar(80) | NO |  |  |
| user_id | varchar(255) | YES |  |  |
| expires | timestamp | NO |  |  |
| scope | varchar(2000) | YES |  |  |

### ohrm_oauth_scope

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| scope | longtext | NO |  |  |
| is_default | tinyint(1) | NO |  |  |

### ohrm_oauth_user

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| username | varchar(255) | NO | PRI |  |
| password | varchar(2000) | YES |  |  |
| first_name | varchar(255) | YES |  |  |
| last_name | varchar(255) | YES |  |  |

### ohrm_openid_provider

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) | NO | PRI |  |
| provider_name | varchar(40) | YES |  |  |
| provider_url | varchar(2000) | YES |  |  |
| status | tinyint(1) | NO |  |  |
| require_verified_email | tinyint(1) | NO |  |  |
| require_matching_subject | tinyint(1) | NO |  |  |

### ohrm_openid_user_identity

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| user_id | int(10) | YES | MUL | ohrm_user.id |
| provider_id | int(10) | YES | MUL | ohrm_openid_provider.id |
| user_identity | varchar(255) | YES |  |  |

### ohrm_reset_password

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) unsigned | NO | PRI |  |
| reset_email | varchar(60) | NO |  |  |
| reset_request_date | datetime | NO |  |  |
| reset_code | varchar(200) | NO |  |  |
| expired | tinyint(1) | NO |  |  |

### ohrm_rest_api_usage

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| client_id | varchar(255) | YES |  |  |
| user_id | varchar(255) | YES |  |  |
| scope | varchar(255) | YES |  |  |
| method | varchar(255) | YES |  |  |
| module | varchar(255) | YES |  |  |
| action | varchar(255) | YES |  |  |
| path | varchar(255) | YES |  |  |
| parameters | smallint(6) | YES |  |  |
| created_at | datetime | YES |  |  |

### ohrm_screen

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(100) | NO |  |  |
| module_id | int(11) | NO | MUL | ohrm_module.id |
| action_url | varchar(255) | NO |  |  |
| menu_configurator | varchar(255) | YES |  |  |

### ohrm_user

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) | NO | PRI |  |
| user_role_id | int(10) | NO | MUL | ohrm_user_role.id |
| emp_number | int(13) | YES | MUL | hs_hr_employee.emp_number |
| user_name | varchar(40) | YES |  |  |
| user_password | varchar(255) | YES |  |  |
| deleted | tinyint(1) | NO |  |  |
| status | tinyint(1) | NO |  |  |
| date_entered | datetime | YES |  |  |
| date_modified | datetime | YES |  |  |
| modified_user_id | int(10) | YES | MUL |  |
| created_by | int(10) | YES | MUL |  |

### ohrm_user_auth_provider

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| user_id | int(11) | NO | MUL | ohrm_user.id |
| provider_type | int(11) | NO |  |  |
| ldap_user_hash | varchar(255) | YES |  |  |
| ldap_user_dn | varchar(255) | YES |  |  |
| ldap_user_unique_id | varchar(255) | YES |  |  |

### ohrm_user_role

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) | NO | PRI |  |
| name | varchar(255) | NO | UNI |  |
| display_name | varchar(255) | NO |  |  |
| is_assignable | tinyint(1) | YES |  |  |
| is_predefined | tinyint(1) | YES |  |  |

### ohrm_user_role_data_group

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| user_role_id | int(11) | YES | MUL | ohrm_user_role.id |
| data_group_id | int(11) | YES | MUL | ohrm_data_group.id |
| can_read | tinyint(4) | YES |  |  |
| can_create | tinyint(4) | YES |  |  |
| can_update | tinyint(4) | YES |  |  |
| can_delete | tinyint(4) | YES |  |  |
| self | tinyint(4) | YES |  |  |

### ohrm_user_role_screen

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| user_role_id | int(11) | NO | MUL | ohrm_user_role.id |
| screen_id | int(11) | NO | MUL | ohrm_screen.id |
| can_read | tinyint(1) | NO |  |  |
| can_create | tinyint(1) | NO |  |  |
| can_update | tinyint(1) | NO |  |  |
| can_delete | tinyint(1) | NO |  |  |

## Organization and job setup (23)

### hs_hr_country

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| cou_code | char(2) | NO | PRI |  |
| name | varchar(80) | NO |  |  |
| cou_name | varchar(80) | NO |  |  |
| iso3 | char(3) | YES |  |  |
| numcode | smallint(6) | YES |  |  |

### hs_hr_currency_type

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| code | int(11) | NO |  |  |
| currency_id | varchar(3) | NO | PRI |  |
| currency_name | varchar(70) | NO |  |  |

### hs_hr_payperiod

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| payperiod_code | varchar(13) | NO | PRI |  |
| payperiod_name | varchar(100) | YES |  |  |

### hs_hr_pay_period

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| start_date | date | NO |  |  |
| end_date | date | NO |  |  |
| close_date | date | NO |  |  |
| check_date | date | NO |  |  |
| timesheet_aproval_due_date | date | NO |  |  |

### hs_hr_province

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| province_name | varchar(40) | NO |  |  |
| province_code | char(2) | NO |  |  |
| cou_code | char(2) | NO |  |  |

### ohrm_education

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(100) | NO |  |  |

### ohrm_i18n_language

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(255) | YES |  |  |
| code | varchar(100) | NO | UNI |  |
| enabled | smallint(5) unsigned | YES |  |  |
| added | smallint(5) unsigned | YES |  |  |
| modified_at | datetime | YES |  |  |

### ohrm_job_category

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(60) | YES |  |  |

### ohrm_job_specification_attachment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(13) | NO | PRI |  |
| job_title_id | int(13) | NO | MUL | ohrm_job_title.id |
| file_name | varchar(200) | NO |  |  |
| file_type | varchar(200) | YES |  |  |
| file_size | int(11) | NO |  |  |
| file_content | mediumblob | YES |  |  |

### ohrm_job_title

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(13) | NO | PRI |  |
| job_title | varchar(100) | NO |  |  |
| job_description | varchar(400) | YES |  |  |
| note | varchar(400) | YES |  |  |
| is_deleted | tinyint(1) | YES |  |  |

### ohrm_language

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(120) | YES |  |  |

### ohrm_license

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(100) | NO |  |  |

### ohrm_location

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(110) | NO |  |  |
| country_code | varchar(3) | NO | MUL | hs_hr_country.cou_code |
| province | varchar(60) | YES |  |  |
| city | varchar(60) | YES |  |  |
| address | varchar(255) | YES |  |  |
| zip_code | varchar(35) | YES |  |  |
| phone | varchar(35) | YES |  |  |
| fax | varchar(35) | YES |  |  |
| notes | varchar(255) | YES |  |  |

### ohrm_membership

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| name | varchar(100) | NO |  |  |

### ohrm_nationality

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| name | varchar(100) | NO |  |  |

### ohrm_operational_country

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| country_code | char(2) | YES | MUL | hs_hr_country.cou_code |

### ohrm_organization_gen_info

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(4) | NO | PRI |  |
| name | varchar(100) | NO |  |  |
| tax_id | varchar(30) | YES |  |  |
| registration_number | varchar(30) | YES |  |  |
| phone | varchar(30) | YES |  |  |
| fax | varchar(30) | YES |  |  |
| email | varchar(30) | YES |  |  |
| country | varchar(30) | YES |  |  |
| province | varchar(30) | YES |  |  |
| city | varchar(30) | YES |  |  |
| zip_code | varchar(30) | YES |  |  |
| street1 | varchar(100) | YES |  |  |
| street2 | varchar(100) | YES |  |  |
| note | varchar(255) | YES |  |  |

### ohrm_pay_grade

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(60) | YES | UNI |  |

### ohrm_pay_grade_currency

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| pay_grade_id | int(11) | NO | PRI | ohrm_pay_grade.id |
| currency_id | varchar(3) | NO | PRI | hs_hr_currency_type.currency_id |
| min_salary | double | YES |  |  |
| max_salary | double | YES |  |  |

### ohrm_skill

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(120) | YES |  |  |
| description | text | YES |  |  |

### ohrm_subunit

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(6) | NO | PRI |  |
| name | varchar(100) | NO | UNI |  |
| unit_id | varchar(100) | YES |  |  |
| description | varchar(400) | YES |  |  |
| lft | smallint(6) unsigned | YES |  |  |
| rgt | smallint(6) unsigned | YES |  |  |
| level | smallint(6) unsigned | YES |  |  |

### ohrm_workspace_notification_registration_subunit

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| registration_id | int(11) | NO | PRI | ohrm_workspace_notification_registration.id |
| subunit_id | int(11) | NO | PRI | ohrm_subunit.id |

### ohrm_work_shift

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(250) | NO |  |  |
| hours_per_day | decimal(4,2) | NO |  |  |
| start_time | time | NO |  |  |
| end_time | time | NO |  |  |

## Leave (12)

### ohrm_holiday

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| description | text | YES |  |  |
| date | date | YES |  |  |
| recurring | tinyint(3) unsigned | YES |  |  |
| length | int(10) unsigned | YES |  |  |
| operational_country_id | int(10) unsigned | YES | MUL | ohrm_operational_country.id |

### ohrm_leave

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| date | date | YES |  |  |
| length_hours | decimal(6,2) unsigned | YES |  |  |
| length_days | decimal(6,4) unsigned | YES |  |  |
| status | smallint(6) | YES |  |  |
| leave_request_id | int(10) unsigned | NO | MUL | ohrm_leave_request.id |
| leave_type_id | int(10) unsigned | NO | MUL | ohrm_leave_type.id |
| emp_number | int(7) | NO |  |  |
| start_time | time | YES |  |  |
| end_time | time | YES |  |  |
| duration_type | tinyint(4) | NO |  |  |

### ohrm_leave_comment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| leave_id | int(11) | NO | MUL | ohrm_leave.id |
| created | datetime | YES |  |  |
| created_by_id | int(10) | YES | MUL | ohrm_user.id |
| created_by_emp_number | int(7) | YES | MUL | hs_hr_employee.emp_number |
| comments | varchar(255) | YES |  |  |

### ohrm_leave_entitlement

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| emp_number | int(7) | NO | MUL | hs_hr_employee.emp_number |
| no_of_days | decimal(19,15) | NO |  |  |
| days_used | decimal(8,4) | NO |  |  |
| leave_type_id | int(10) unsigned | NO | MUL | ohrm_leave_type.id |
| from_date | datetime | NO |  |  |
| to_date | datetime | YES |  |  |
| credited_date | datetime | YES |  |  |
| note | varchar(255) | YES |  |  |
| entitlement_type | int(10) unsigned | NO | MUL | ohrm_leave_entitlement_type.id |
| deleted | tinyint(1) | NO |  |  |
| created_by_id | int(10) | YES | MUL | ohrm_user.id |

### ohrm_leave_entitlement_type

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| name | varchar(50) | NO |  |  |
| is_editable | tinyint(1) | NO |  |  |

### ohrm_leave_leave_entitlement

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| leave_id | int(11) | NO | MUL | ohrm_leave.id |
| entitlement_id | int(10) unsigned | NO | MUL | ohrm_leave_entitlement.id |
| length_days | decimal(6,4) unsigned | YES |  |  |

### ohrm_leave_period_history

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| leave_period_start_month | int(11) | NO |  |  |
| leave_period_start_day | int(11) | NO |  |  |
| created_at | date | NO |  |  |

### ohrm_leave_request

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| leave_type_id | int(10) unsigned | NO | MUL | ohrm_leave_type.id |
| date_applied | date | NO |  |  |
| emp_number | int(7) | NO | MUL | hs_hr_employee.emp_number |

### ohrm_leave_request_comment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| leave_request_id | int(10) unsigned | NO | MUL | ohrm_leave_request.id |
| created | datetime | YES |  |  |
| created_by_id | int(10) | YES | MUL | ohrm_user.id |
| created_by_emp_number | int(7) | YES | MUL | hs_hr_employee.emp_number |
| comments | varchar(255) | YES |  |  |

### ohrm_leave_status

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| status | smallint(6) | NO |  |  |
| name | varchar(100) | NO |  |  |

### ohrm_leave_type

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| name | varchar(50) | NO |  |  |
| deleted | tinyint(1) | NO |  |  |
| exclude_in_reports_if_no_entitlement | tinyint(1) | NO |  |  |
| operational_country_id | int(10) unsigned | YES | MUL | ohrm_operational_country.id |

### ohrm_work_week

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(10) unsigned | NO | PRI |  |
| operational_country_id | int(10) unsigned | YES | MUL | ohrm_operational_country.id |
| mon | tinyint(3) unsigned | NO |  |  |
| tue | tinyint(3) unsigned | NO |  |  |
| wed | tinyint(3) unsigned | NO |  |  |
| thu | tinyint(3) unsigned | NO |  |  |
| fri | tinyint(3) unsigned | NO |  |  |
| sat | tinyint(3) unsigned | NO |  |  |
| sun | tinyint(3) unsigned | NO |  |  |

## Recruitment (9)

### ohrm_job_candidate

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| first_name | varchar(30) | NO |  |  |
| middle_name | varchar(30) | YES |  |  |
| last_name | varchar(30) | NO |  |  |
| email | varchar(100) | NO |  |  |
| contact_number | varchar(30) | YES |  |  |
| status | int(4) | NO |  |  |
| comment | text | YES |  |  |
| mode_of_application | int(4) | NO |  |  |
| date_of_application | date | NO |  |  |
| cv_file_id | int(13) | YES |  |  |
| cv_text_version | text | YES |  |  |
| keywords | varchar(255) | YES |  |  |
| added_person | int(13) | YES | MUL | hs_hr_employee.emp_number |
| consent_to_keep_data | tinyint(1) | NO |  |  |

### ohrm_job_candidate_attachment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(13) | NO | PRI |  |
| candidate_id | int(13) | NO | MUL | ohrm_job_candidate.id |
| file_name | varchar(200) | NO |  |  |
| file_type | varchar(200) | YES |  |  |
| file_size | int(11) | NO |  |  |
| file_content | mediumblob | YES |  |  |
| attachment_type | int(4) | YES |  |  |

### ohrm_job_candidate_history

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(13) | NO | PRI |  |
| candidate_id | int(13) | NO | MUL | ohrm_job_candidate.id |
| vacancy_id | int(13) | YES | MUL | ohrm_job_vacancy.id |
| candidate_vacancy_name | varchar(255) | YES |  |  |
| interview_id | int(13) | YES | MUL | ohrm_job_interview.id |
| action | int(4) | NO |  |  |
| performed_by | int(13) | YES | MUL | hs_hr_employee.emp_number |
| performed_date | datetime | NO |  |  |
| note | text | YES |  |  |
| interviewers | varchar(255) | YES |  |  |

### ohrm_job_candidate_vacancy

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | UNI |  |
| candidate_id | int(13) | NO | PRI | ohrm_job_candidate.id |
| vacancy_id | int(13) | NO | PRI | ohrm_job_vacancy.id |
| status | varchar(100) | NO |  |  |
| applied_date | date | NO |  |  |

### ohrm_job_interview

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(13) | NO | PRI |  |
| candidate_vacancy_id | int(13) | YES | MUL | ohrm_job_candidate_vacancy.id |
| candidate_id | int(13) | YES | MUL | ohrm_job_candidate.id |
| interview_name | varchar(100) | NO |  |  |
| interview_date | date | YES |  |  |
| interview_time | time | YES |  |  |
| note | text | YES |  |  |

### ohrm_job_interview_attachment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(13) | NO | PRI |  |
| interview_id | int(13) | NO | MUL | ohrm_job_interview.id |
| file_name | varchar(200) | NO |  |  |
| file_type | varchar(200) | YES |  |  |
| file_size | int(11) | NO |  |  |
| file_content | mediumblob | YES |  |  |
| attachment_type | int(4) | YES |  |  |
| comment | varchar(255) | YES |  |  |

### ohrm_job_interview_interviewer

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| interview_id | int(13) | NO | PRI | ohrm_job_interview.id |
| interviewer_id | int(13) | NO | PRI | hs_hr_employee.emp_number |

### ohrm_job_vacancy

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| job_title_code | int(4) | NO | MUL | ohrm_job_title.id |
| hiring_manager_id | int(13) | YES | MUL | hs_hr_employee.emp_number |
| name | varchar(100) | NO |  |  |
| description | text | YES |  |  |
| no_of_positions | int(13) | YES |  |  |
| status | tinyint(1) | NO |  |  |
| published_in_feed | tinyint(1) | NO |  |  |
| defined_time | datetime | NO |  |  |
| updated_time | datetime | NO |  |  |

### ohrm_job_vacancy_attachment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(13) | NO | PRI |  |
| vacancy_id | int(13) | NO | MUL | ohrm_job_vacancy.id |
| file_name | varchar(200) | NO |  |  |
| file_type | varchar(200) | YES |  |  |
| file_size | int(11) | NO |  |  |
| file_content | mediumblob | YES |  |  |
| attachment_type | int(4) | YES |  |  |
| comment | varchar(255) | YES |  |  |

## Time and attendance (8)

### ohrm_attendance_record

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| employee_id | bigint(20) | NO | MUL |  |
| punch_in_utc_time | datetime | YES |  |  |
| punch_in_note | varchar(255) | YES |  |  |
| punch_in_time_offset | varchar(255) | YES |  |  |
| punch_in_user_time | datetime | YES |  |  |
| punch_out_utc_time | datetime | YES |  |  |
| punch_out_note | varchar(255) | YES |  |  |
| punch_out_time_offset | varchar(255) | YES |  |  |
| punch_out_user_time | datetime | YES |  |  |
| state | varchar(255) | NO |  |  |
| punch_in_timezone_name | varchar(100) | YES |  |  |
| punch_out_timezone_name | varchar(100) | YES |  |  |

### ohrm_customer

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| customer_id | int(11) | NO | PRI |  |
| name | varchar(100) | NO |  |  |
| description | varchar(255) | YES |  |  |
| is_deleted | tinyint(1) | YES |  |  |

### ohrm_project

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| project_id | int(11) | NO | PRI |  |
| customer_id | int(11) | NO | MUL |  |
| name | varchar(100) | YES |  |  |
| description | varchar(256) | YES |  |  |
| is_deleted | tinyint(1) | YES |  |  |

### ohrm_project_activity

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| activity_id | int(11) | NO | PRI |  |
| project_id | int(11) | NO | MUL | ohrm_project.project_id |
| name | varchar(110) | YES |  |  |
| is_deleted | tinyint(1) | YES |  |  |

### ohrm_project_admin

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| project_id | int(11) | NO | PRI | ohrm_project.project_id |
| emp_number | int(11) | NO | PRI | hs_hr_employee.emp_number |

### ohrm_timesheet

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| timesheet_id | bigint(20) | NO | PRI |  |
| state | varchar(255) | NO |  |  |
| start_date | date | NO |  |  |
| end_date | date | NO |  |  |
| employee_id | bigint(20) | NO |  |  |

### ohrm_timesheet_action_log

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| timesheet_action_log_id | bigint(20) | NO | PRI |  |
| comment | varchar(255) | YES |  |  |
| action | varchar(255) | YES |  |  |
| date_time | date | NO |  |  |
| performed_by | int(11) | YES | MUL | ohrm_user.id |
| timesheet_id | bigint(20) | NO | MUL |  |

### ohrm_timesheet_item

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| timesheet_item_id | bigint(20) | NO | PRI |  |
| timesheet_id | bigint(20) | NO | MUL |  |
| date | date | NO |  |  |
| duration | bigint(20) | YES |  |  |
| comment | text | YES |  |  |
| project_id | bigint(20) | NO |  |  |
| employee_id | bigint(20) | NO |  |  |
| activity_id | bigint(20) | NO | MUL |  |

## Buzz (8)

### ohrm_buzz_comment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| share_id | bigint(20) | NO | MUL | ohrm_buzz_share.id |
| employee_number | int(11) | NO | MUL | hs_hr_employee.emp_number |
| number_of_likes | int(11) | YES |  |  |
| comment_text | mediumtext | YES |  |  |
| comment_time | datetime | YES |  |  |
| updated_at | datetime | YES |  |  |
| comment_utc_time | datetime | NO |  |  |
| updated_utc_time | datetime | YES |  |  |

### ohrm_buzz_like_on_comment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| comment_id | bigint(20) | NO | MUL | ohrm_buzz_comment.id |
| employee_number | int(11) | NO | MUL | hs_hr_employee.emp_number |
| like_time | datetime | YES |  |  |
| like_utc_time | datetime | NO |  |  |

### ohrm_buzz_like_on_share

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| share_id | bigint(20) | NO | MUL | ohrm_buzz_share.id |
| employee_number | int(11) | NO | MUL | hs_hr_employee.emp_number |
| like_time | datetime | YES |  |  |
| like_utc_time | datetime | NO |  |  |

### ohrm_buzz_link

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| post_id | bigint(20) | NO | MUL | ohrm_buzz_post.id |
| link | longtext | NO |  |  |
| original_link | longtext | YES |  |  |

### ohrm_buzz_notification_metadata

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| emp_number | int(11) | NO | PRI | hs_hr_employee.emp_number |
| last_notification_view_time | datetime | YES |  |  |
| last_buzz_view_time | datetime | YES |  |  |
| last_clear_notifications | datetime | YES |  |  |

### ohrm_buzz_photo

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| post_id | bigint(20) | NO | MUL | ohrm_buzz_post.id |
| photo | mediumblob | YES |  |  |
| filename | varchar(100) | YES |  |  |
| file_type | varchar(50) | YES |  |  |
| size | varchar(20) | YES |  |  |
| width | varchar(20) | YES |  |  |
| height | varchar(20) | YES |  |  |

### ohrm_buzz_post

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| employee_number | int(11) | NO | MUL | hs_hr_employee.emp_number |
| text | mediumtext | YES |  |  |
| post_time | datetime | YES |  |  |
| updated_at | datetime | YES |  |  |
| post_utc_time | datetime | NO |  |  |
| updated_utc_time | datetime | YES |  |  |

### ohrm_buzz_share

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| post_id | bigint(20) | NO | MUL | ohrm_buzz_post.id |
| employee_number | int(11) | NO | MUL | hs_hr_employee.emp_number |
| number_of_likes | int(11) | YES |  |  |
| number_of_comments | int(11) | YES |  |  |
| share_time | datetime | YES |  |  |
| type | smallint(6) | NO |  |  |
| text | mediumtext | YES |  |  |
| updated_at | datetime | YES |  |  |
| share_utc_time | datetime | NO |  |  |
| updated_utc_time | datetime | YES |  |  |

## Performance (8)

### ohrm_kpi

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | bigint(20) | NO | PRI |  |
| job_title_code | int(13) | NO | MUL | ohrm_job_title.id |
| kpi_indicators | varchar(255) | YES |  |  |
| min_rating | int(7) | YES |  |  |
| max_rating | int(7) | YES |  |  |
| default_kpi | smallint(1) | YES |  |  |
| deleted_at | datetime | YES |  |  |

### ohrm_performance_review

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(7) | NO | PRI |  |
| status_id | int(7) | YES |  |  |
| employee_number | int(7) | YES | MUL | hs_hr_employee.emp_number |
| work_period_start | date | YES |  |  |
| work_period_end | date | YES |  |  |
| job_title_code | int(7) | YES |  |  |
| department_id | int(7) | YES |  |  |
| due_date | date | YES |  |  |
| completed_date | date | YES |  |  |
| activated_date | datetime | YES |  |  |
| final_comment | text | YES |  |  |
| final_rate | decimal(18,2) | YES |  |  |

### ohrm_performance_track

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| emp_number | int(7) | NO | MUL | hs_hr_employee.emp_number |
| tracker_name | varchar(200) | NO |  |  |
| added_date | timestamp | YES |  |  |
| added_by | int(11) | YES | MUL | hs_hr_employee.emp_number |
| status | int(11) | YES |  |  |
| modified_date | timestamp | YES |  |  |

### ohrm_performance_tracker_log

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| performance_track_id | int(11) | YES | MUL | ohrm_performance_track.id |
| log | varchar(150) | YES |  |  |
| comment | varchar(3000) | YES |  |  |
| status | int(11) | YES |  |  |
| added_date | timestamp | YES |  |  |
| modified_date | timestamp | YES |  |  |
| reviewer_id | int(7) | YES | MUL | hs_hr_employee.emp_number |
| achievement | varchar(45) | YES |  |  |
| user_id | int(10) | YES | MUL | ohrm_user.id |

### ohrm_performance_tracker_reviewer

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| performance_track_id | int(11) | NO | MUL | ohrm_performance_track.id |
| reviewer_id | int(7) | NO | MUL | hs_hr_employee.emp_number |
| added_date | timestamp | YES |  |  |
| status | int(2) | YES |  |  |

### ohrm_reviewer

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(7) | NO | PRI |  |
| review_id | int(7) | YES | MUL | ohrm_performance_review.id |
| employee_number | int(7) | YES |  |  |
| status | int(7) | YES |  |  |
| reviewer_group_id | int(7) | YES |  |  |
| completed_date | datetime | YES |  |  |
| comment | text | YES |  |  |

### ohrm_reviewer_group

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(7) | NO | PRI |  |
| name | varchar(50) | YES |  |  |
| piority | int(7) | YES |  |  |

### ohrm_reviewer_rating

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| rating | decimal(18,2) | YES |  |  |
| kpi_id | int(7) | YES |  |  |
| review_id | int(7) | YES | MUL | ohrm_performance_review.id |
| reviewer_id | int(7) | NO | MUL | ohrm_reviewer.id |
| comment | text | YES |  |  |

## Claims (5)

### ohrm_claim_attachment

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| request_id | int(11) | NO | PRI | ohrm_claim_request.id |
| eattach_id | bigint(20) | NO | PRI |  |
| eattach_size | int(11) | YES |  |  |
| eattach_desc | varchar(1000) | YES |  |  |
| eattach_filename | varchar(1000) | YES |  |  |
| eattach_attachment | longblob | YES |  |  |
| eattach_type | varchar(200) | YES |  |  |
| attached_by | int(11) | YES | MUL | hs_hr_employee.emp_number |
| attached_time | datetime | YES |  |  |

### ohrm_claim_event

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(100) | NO |  |  |
| description | text | YES |  |  |
| added_by | int(11) | YES | MUL | ohrm_user.id |
| status | tinyint(1) | YES |  |  |
| is_deleted | tinyint(1) | NO |  |  |

### ohrm_claim_request

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| emp_number | int(11) | YES | MUL | hs_hr_employee.emp_number |
| added_by | int(11) | YES | MUL | ohrm_user.id |
| reference_id | varchar(255) | NO |  |  |
| event_type_id | int(11) | YES | MUL | ohrm_claim_event.id |
| description | varchar(1000) | YES |  |  |
| currency_id | varchar(3) | NO | MUL | hs_hr_currency_type.currency_id |
| is_deleted | smallint(6) | NO |  |  |
| status | varchar(255) | YES |  |  |
| created_date | datetime | YES |  |  |
| submitted_date | datetime | YES |  |  |

### ohrm_expense

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| expense_type_id | int(11) | YES | MUL | ohrm_expense_type.id |
| date | datetime | YES |  |  |
| amount | decimal(12,2) | YES |  |  |
| note | varchar(1000) | YES |  |  |
| request_id | int(11) | YES | MUL | ohrm_claim_request.id |
| is_deleted | tinyint(1) | NO |  |  |

### ohrm_expense_type

| Column | Type | Null | Key | References |
|---|---|---|---|---|
| id | int(11) | NO | PRI |  |
| name | varchar(100) | NO |  |  |
| description | varchar(1000) | YES |  |  |
| added_by | int(11) | YES | MUL | ohrm_user.id |
| status | tinyint(1) | YES |  |  |
| is_deleted | tinyint(1) | NO |  |  |
