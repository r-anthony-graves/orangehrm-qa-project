# OrangeHRM database ER diagrams

171 tables, 172 declared foreign keys, from `schema.sql` (structure only, no row data). Area grouping follows [schema.md](schema.md).

How to read these:

- Each diagram is one area. Only key columns (PK / FK) are drawn; [schema.md](schema.md) has every column.
- A table outside the area that a member points to is drawn as a stub showing just its primary key.
- Parent side `||` means the FK column is NOT NULL, `|o` means it is nullable. Child side `o{` is one-to-many, `o|` means the FK is the whole primary key or is unique (one-to-one).
- Only declared FK constraints are drawn. Some links exist only in application code (for example `ohrm_attendance_record.employee_id`, `ohrm_timesheet_item.project_id`, `ohrm_leave.emp_number`), so they are absent here.
- Diagrams render on GitHub and in any Mermaid-aware viewer.

## Area overview

Arrows point from the area that holds the FK to the area it references.

```mermaid
flowchart LR
    A0["Authentication and access<br/>26 tables"]
    A1["Buzz<br/>8 tables"]
    A2["Claims<br/>5 tables"]
    A3["Employee (PIM)<br/>30 tables"]
    A4["Leave<br/>12 tables"]
    A5["Organization and job setup<br/>23 tables"]
    A6["Performance<br/>8 tables"]
    A7["Recruitment<br/>9 tables"]
    A8["System and configuration<br/>42 tables"]
    A9["Time and attendance<br/>8 tables"]
    A0 -->|1 FK| A3
    A0 -->|2 FK| A8
    A1 -->|6 FK| A3
    A2 -->|3 FK| A0
    A2 -->|2 FK| A3
    A2 -->|1 FK| A5
    A3 -->|14 FK| A5
    A3 -->|1 FK| A8
    A4 -->|3 FK| A0
    A4 -->|4 FK| A3
    A4 -->|3 FK| A5
    A5 -->|1 FK| A8
    A6 -->|1 FK| A0
    A6 -->|5 FK| A3
    A6 -->|1 FK| A5
    A7 -->|4 FK| A3
    A7 -->|1 FK| A5
    A8 -->|3 FK| A0
    A8 -->|1 FK| A3
    A8 -->|2 FK| A5
    A9 -->|1 FK| A0
    A9 -->|1 FK| A3
```

## System and configuration

42 tables, 33 FK relationships, 4 referenced table(s) from other areas.

```mermaid
erDiagram
    direction LR
    ohrm_composite_display_field {
        bigint_20 composite_display_field_id PK
        bigint_20 report_group_id FK
        int_10__unsigned display_field_group_id FK
    }
    ohrm_display_field {
        bigint_20 display_field_id PK
        bigint_20 report_group_id FK
        int_10__unsigned display_field_group_id FK
    }
    ohrm_display_field_group {
        int_10__unsigned id PK
        bigint_20 report_group_id FK
    }
    ohrm_email {
        int_6 id PK
    }
    ohrm_email_notification {
        int_6 id PK
    }
    ohrm_email_processor {
        int_6 id PK
        int_6 email_id FK
    }
    ohrm_email_subscriber {
        int_6 id PK
        int_6 notification_id FK
    }
    ohrm_filter_field {
        bigint_20 filter_field_id PK
        bigint_20 report_group_id FK
    }
    ohrm_group_field {
        bigint_20 group_field_id PK
    }
    ohrm_home_page {
        int_11 id PK
        int_11 user_role_id FK
    }
    ohrm_i18n_error {
        varchar_255 name PK
    }
    ohrm_i18n_group {
        int_11 id PK
    }
    ohrm_i18n_import_error {
        int_11 id PK
        int_11 lang_string_id FK
        int_11 language_id FK
        varchar_255 error_name FK
        int_11 imported_by FK
    }
    ohrm_i18n_lang_string {
        int_11 id PK
        int_11 group_id FK
    }
    ohrm_i18n_translate {
        int_11 id PK
        int_11 lang_string_id FK
        int_11 language_id FK
    }
    ohrm_menu_item {
        int_11 id PK
        int_11 screen_id FK
    }
    ohrm_module {
        int_11 id PK
    }
    ohrm_module_default_page {
        int_11 id PK
        int_11 module_id FK
        int_11 user_role_id FK
    }
    ohrm_report {
        bigint_20 report_id PK
        bigint_20 report_group_id FK
    }
    ohrm_report_group {
        bigint_20 report_group_id PK
    }
    ohrm_selected_composite_display_field {
        bigint_20 id PK
        bigint_20 composite_display_field_id PK,FK
        bigint_20 report_id PK,FK
    }
    ohrm_selected_display_field {
        bigint_20 id PK
        bigint_20 display_field_id PK,FK
        bigint_20 report_id PK,FK
    }
    ohrm_selected_display_field_group {
        int_10__unsigned id PK
        bigint_20 report_id FK
        int_10__unsigned display_field_group_id FK
    }
    ohrm_selected_filter_field {
        bigint_20 report_id PK,FK
        bigint_20 filter_field_id PK,FK
    }
    ohrm_selected_group_field {
        bigint_20 group_field_id PK,FK
        bigint_20 summary_display_field_id PK,FK
        bigint_20 report_id PK,FK
    }
    ohrm_summary_display_field {
        bigint_20 summary_display_field_id PK
        int_10__unsigned display_field_group_id FK
    }
    ohrm_workspace_notification_log {
        int_11 id PK
        int_11 registration_id FK
    }
    ohrm_workspace_notification_registration {
        int_11 id PK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    ohrm_i18n_language {
        int_11 id PK
    }
    ohrm_screen {
        int_11 id PK
    }
    ohrm_user_role {
        int_10 id PK
    }
    hs_hr_employee ||--o{ ohrm_i18n_import_error : "imported_by"
    ohrm_composite_display_field ||--o{ ohrm_selected_composite_display_field : "composite_display_field_id"
    ohrm_display_field ||--o{ ohrm_selected_display_field : "display_field_id"
    ohrm_display_field_group |o--o{ ohrm_composite_display_field : "display_field_group_id"
    ohrm_display_field_group |o--o{ ohrm_display_field : "display_field_group_id"
    ohrm_display_field_group |o--o{ ohrm_summary_display_field : "display_field_group_id"
    ohrm_display_field_group ||--o{ ohrm_selected_display_field_group : "display_field_group_id"
    ohrm_email ||--o{ ohrm_email_processor : "email_id"
    ohrm_email_notification ||--o{ ohrm_email_subscriber : "notification_id"
    ohrm_filter_field ||--o{ ohrm_selected_filter_field : "filter_field_id"
    ohrm_group_field ||--o{ ohrm_selected_group_field : "group_field_id"
    ohrm_i18n_error ||--o{ ohrm_i18n_import_error : "error_name"
    ohrm_i18n_group |o--o{ ohrm_i18n_lang_string : "group_id"
    ohrm_i18n_lang_string |o--o{ ohrm_i18n_translate : "lang_string_id"
    ohrm_i18n_lang_string ||--o{ ohrm_i18n_import_error : "lang_string_id"
    ohrm_i18n_language |o--o{ ohrm_i18n_translate : "language_id"
    ohrm_i18n_language ||--o{ ohrm_i18n_import_error : "language_id"
    ohrm_module ||--o{ ohrm_module_default_page : "module_id"
    ohrm_report ||--o{ ohrm_selected_composite_display_field : "report_id"
    ohrm_report ||--o{ ohrm_selected_display_field : "report_id"
    ohrm_report ||--o{ ohrm_selected_display_field_group : "report_id"
    ohrm_report ||--o{ ohrm_selected_filter_field : "report_id"
    ohrm_report ||--o{ ohrm_selected_group_field : "report_id"
    ohrm_report_group ||--o{ ohrm_composite_display_field : "report_group_id"
    ohrm_report_group ||--o{ ohrm_display_field : "report_group_id"
    ohrm_report_group ||--o{ ohrm_display_field_group : "report_group_id"
    ohrm_report_group ||--o{ ohrm_filter_field : "report_group_id"
    ohrm_report_group ||--o{ ohrm_report : "report_group_id"
    ohrm_screen |o--o{ ohrm_menu_item : "screen_id"
    ohrm_summary_display_field ||--o{ ohrm_selected_group_field : "summary_display_field_id"
    ohrm_user_role ||--o{ ohrm_home_page : "user_role_id"
    ohrm_user_role ||--o{ ohrm_module_default_page : "user_role_id"
    ohrm_workspace_notification_registration |o--o{ ohrm_workspace_notification_log : "registration_id"
```

Standalone tables in this area (no declared FK in or out), 14: `abstract_display_field`, `hs_hr_config`, `hs_hr_district`, `hs_hr_unique_id`, `ohrm_email_configuration`, `ohrm_mail_queue`, `ohrm_migration_log`, `ohrm_plugin`, `ohrm_registration_event_queue`, `ohrm_task_scheduler_log`, `ohrm_theme`, `ohrm_upgrade_history`, `ohrm_workflow_state_machine`, `ohrm_ws_consumer`.

## Employee (PIM)

30 tables, 41 FK relationships, 14 referenced table(s) from other areas.

```mermaid
erDiagram
    direction LR
    hs_hr_emp_attachment {
        int_7 emp_number PK,FK
        int_11 eattach_id PK
    }
    hs_hr_emp_basicsalary {
        int_11 id PK
        int_7 emp_number FK
        int_11 sal_grd_code FK
        varchar_3 currency_id FK
        varchar_13 payperiod_code FK
    }
    hs_hr_emp_children {
        int_7 emp_number PK,FK
        decimal_2 ec_seqno PK
    }
    hs_hr_emp_contract_extend {
        int_7 emp_number PK,FK
        decimal_10 econ_extend_id PK
    }
    hs_hr_emp_dependents {
        int_7 emp_number PK,FK
        decimal_2 ed_seqno PK
    }
    hs_hr_emp_directdebit {
        int_11 id PK
        int_11 salary_id FK
    }
    hs_hr_emp_emergency_contacts {
        int_7 emp_number PK,FK
        decimal_2 eec_seqno PK
    }
    hs_hr_emp_history_of_ealier_pos {
        int_7 emp_number PK,FK
        decimal_2 emp_seqno PK
    }
    hs_hr_emp_language {
        int_7 emp_number PK,FK
        int_11 lang_id PK,FK
        smallint_6 fluency PK
    }
    hs_hr_emp_locations {
        int_11 emp_number PK,FK
        int_11 location_id PK,FK
    }
    hs_hr_emp_passport {
        int_7 emp_number PK,FK
        decimal_2 ep_seqno PK
    }
    hs_hr_emp_picture {
        int_7 emp_number PK,FK
    }
    hs_hr_emp_reportto {
        int_7 erep_sup_emp_number PK,FK
        int_7 erep_sub_emp_number PK,FK
        int_7 erep_reporting_mode PK,FK
    }
    hs_hr_emp_skill {
        int_7 emp_number FK
        int_11 skill_id FK
    }
    hs_hr_emp_us_tax {
        int_7 emp_number PK,FK
    }
    hs_hr_emp_work_experience {
        int_7 emp_number PK,FK
        decimal_10 eexp_seqno PK
    }
    hs_hr_employee {
        int_11 emp_number PK
        int_4 nation_code FK
        int_13 emp_status FK
        int_7 job_title_code FK
        int_11 eeo_cat_code FK
        int_6 work_station FK
        int_4 termination_id FK
    }
    hs_hr_jobtit_empstat {
        int_7 jobtit_code PK,FK
        int_13 estat_code PK,FK
    }
    ohrm_email_template {
        int_6 id PK
        int_6 email_id FK
    }
    ohrm_emp_education {
        int_11 id PK
        int_11 emp_number FK
        int_11 education_id FK
    }
    ohrm_emp_license {
        int_11 emp_number PK,FK
        int_11 license_id PK,FK
    }
    ohrm_emp_reporting_method {
        int_7 reporting_method_id PK
    }
    ohrm_emp_termination {
        int_4 id PK
        int_4 emp_number FK
        int_4 reason_id FK
    }
    ohrm_emp_termination_reason {
        int_4 id PK
    }
    ohrm_employee_work_shift {
        int_11 work_shift_id PK,FK
        int_11 emp_number PK,FK
    }
    ohrm_employment_status {
        int_11 id PK
    }
    hs_hr_currency_type {
        varchar_3 currency_id PK
    }
    hs_hr_payperiod {
        varchar_13 payperiod_code PK
    }
    ohrm_education {
        int_11 id PK
    }
    ohrm_email {
        int_6 id PK
    }
    ohrm_job_category {
        int_11 id PK
    }
    ohrm_job_title {
        int_13 id PK
    }
    ohrm_language {
        int_11 id PK
    }
    ohrm_license {
        int_11 id PK
    }
    ohrm_location {
        int_11 id PK
    }
    ohrm_nationality {
        int_6 id PK
    }
    ohrm_pay_grade {
        int_11 id PK
    }
    ohrm_skill {
        int_11 id PK
    }
    ohrm_subunit {
        int_6 id PK
    }
    ohrm_work_shift {
        int_11 id PK
    }
    hs_hr_currency_type ||--o{ hs_hr_emp_basicsalary : "currency_id"
    hs_hr_emp_basicsalary ||--o{ hs_hr_emp_directdebit : "salary_id"
    hs_hr_employee |o--o{ ohrm_emp_termination : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_attachment : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_basicsalary : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_children : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_contract_extend : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_dependents : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_emergency_contacts : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_history_of_ealier_pos : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_language : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_locations : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_passport : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_reportto : "erep_sub_emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_reportto : "erep_sup_emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_skill : "emp_number"
    hs_hr_employee ||--o{ hs_hr_emp_work_experience : "emp_number"
    hs_hr_employee ||--o{ ohrm_emp_education : "emp_number"
    hs_hr_employee ||--o{ ohrm_emp_license : "emp_number"
    hs_hr_employee ||--o{ ohrm_employee_work_shift : "emp_number"
    hs_hr_employee ||--o| hs_hr_emp_picture : "emp_number"
    hs_hr_employee ||--o| hs_hr_emp_us_tax : "emp_number"
    hs_hr_payperiod |o--o{ hs_hr_emp_basicsalary : "payperiod_code"
    ohrm_education ||--o{ ohrm_emp_education : "education_id"
    ohrm_email ||--o{ ohrm_email_template : "email_id"
    ohrm_emp_reporting_method ||--o{ hs_hr_emp_reportto : "erep_reporting_mode"
    ohrm_emp_termination |o--o{ hs_hr_employee : "termination_id"
    ohrm_emp_termination_reason |o--o{ ohrm_emp_termination : "reason_id"
    ohrm_employment_status |o--o{ hs_hr_employee : "emp_status"
    ohrm_employment_status ||--o{ hs_hr_jobtit_empstat : "estat_code"
    ohrm_job_category |o--o{ hs_hr_employee : "eeo_cat_code"
    ohrm_job_title |o--o{ hs_hr_employee : "job_title_code"
    ohrm_job_title ||--o{ hs_hr_jobtit_empstat : "jobtit_code"
    ohrm_language ||--o{ hs_hr_emp_language : "lang_id"
    ohrm_license ||--o{ ohrm_emp_license : "license_id"
    ohrm_location ||--o{ hs_hr_emp_locations : "location_id"
    ohrm_nationality |o--o{ hs_hr_employee : "nation_code"
    ohrm_pay_grade |o--o{ hs_hr_emp_basicsalary : "sal_grd_code"
    ohrm_skill ||--o{ hs_hr_emp_skill : "skill_id"
    ohrm_subunit |o--o{ hs_hr_employee : "work_station"
    ohrm_work_shift ||--o{ ohrm_employee_work_shift : "work_shift_id"
```

Standalone tables in this area (no declared FK in or out), 4: `hs_hr_custom_fields`, `hs_hr_emp_member_detail`, `ohrm_employee_event`, `ohrm_employee_subscription`.

## Authentication and access

26 tables, 18 FK relationships, 2 referenced table(s) from other areas.

```mermaid
erDiagram
    direction LR
    ohrm_api_permission {
        int_11 id PK
        int_11 module_id FK
        int_11 data_group_id FK
    }
    ohrm_auth_provider_extra_details {
        int_11 id PK
        int_10 provider_id FK
    }
    ohrm_data_group {
        int_11 id PK
    }
    ohrm_enforce_password {
        int_11 id PK
        int_11 user_id FK
    }
    ohrm_ldap_sync_status {
        int_11 id PK
        int_11 synced_by FK
    }
    ohrm_oauth2_access_token {
        bigint_20 id PK
        bigint_20 client_id FK
    }
    ohrm_oauth2_authorization_code {
        bigint_20 id PK
        bigint_20 client_id FK
    }
    ohrm_oauth2_client {
        bigint_20 id PK
    }
    ohrm_oauth2_refresh_token {
        bigint_20 id PK
        varchar_255 access_token FK
    }
    ohrm_openid_provider {
        int_10 id PK
    }
    ohrm_openid_user_identity {
        int_10 user_id FK
        int_10 provider_id FK
    }
    ohrm_screen {
        int_11 id PK
        int_11 module_id FK
    }
    ohrm_user {
        int_10 id PK
        int_10 user_role_id FK
        int_13 emp_number FK
    }
    ohrm_user_auth_provider {
        int_11 id PK
        int_11 user_id FK
    }
    ohrm_user_role {
        int_10 id PK
    }
    ohrm_user_role_data_group {
        int_11 id PK
        int_11 user_role_id FK
        int_11 data_group_id FK
    }
    ohrm_user_role_screen {
        int_11 id PK
        int_11 user_role_id FK
        int_11 screen_id FK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    ohrm_module {
        int_11 id PK
    }
    hs_hr_employee |o--o{ ohrm_user : "emp_number"
    ohrm_data_group |o--o{ ohrm_api_permission : "data_group_id"
    ohrm_data_group |o--o{ ohrm_user_role_data_group : "data_group_id"
    ohrm_module |o--o{ ohrm_api_permission : "module_id"
    ohrm_module ||--o{ ohrm_screen : "module_id"
    ohrm_oauth2_access_token ||--o{ ohrm_oauth2_refresh_token : "access_token"
    ohrm_oauth2_client ||--o{ ohrm_oauth2_access_token : "client_id"
    ohrm_oauth2_client ||--o{ ohrm_oauth2_authorization_code : "client_id"
    ohrm_openid_provider |o--o{ ohrm_openid_user_identity : "provider_id"
    ohrm_openid_provider ||--o{ ohrm_auth_provider_extra_details : "provider_id"
    ohrm_screen ||--o{ ohrm_user_role_screen : "screen_id"
    ohrm_user |o--o{ ohrm_ldap_sync_status : "synced_by"
    ohrm_user |o--o{ ohrm_openid_user_identity : "user_id"
    ohrm_user ||--o{ ohrm_enforce_password : "user_id"
    ohrm_user ||--o{ ohrm_user_auth_provider : "user_id"
    ohrm_user_role |o--o{ ohrm_user_role_data_group : "user_role_id"
    ohrm_user_role ||--o{ ohrm_user : "user_role_id"
    ohrm_user_role ||--o{ ohrm_user_role_screen : "user_role_id"
```

Standalone tables in this area (no declared FK in or out), 9: `ohrm_login`, `ohrm_oauth_access_token`, `ohrm_oauth_authorization_code`, `ohrm_oauth_client`, `ohrm_oauth_refresh_token`, `ohrm_oauth_scope`, `ohrm_oauth_user`, `ohrm_reset_password`, `ohrm_rest_api_usage`.

## Organization and job setup

23 tables, 7 FK relationships, 1 referenced table(s) from other areas.

```mermaid
erDiagram
    direction LR
    hs_hr_country {
        char_2 cou_code PK
    }
    hs_hr_currency_type {
        varchar_3 currency_id PK
    }
    hs_hr_payperiod {
        varchar_13 payperiod_code PK
    }
    ohrm_education {
        int_11 id PK
    }
    ohrm_i18n_language {
        int_11 id PK
    }
    ohrm_job_category {
        int_11 id PK
    }
    ohrm_job_specification_attachment {
        int_13 id PK
        int_13 job_title_id FK
    }
    ohrm_job_title {
        int_13 id PK
    }
    ohrm_language {
        int_11 id PK
    }
    ohrm_license {
        int_11 id PK
    }
    ohrm_location {
        int_11 id PK
        varchar_3 country_code FK
    }
    ohrm_nationality {
        int_6 id PK
    }
    ohrm_operational_country {
        int_10__unsigned id PK
        char_2 country_code FK
    }
    ohrm_pay_grade {
        int_11 id PK
    }
    ohrm_pay_grade_currency {
        int_11 pay_grade_id PK,FK
        varchar_3 currency_id PK,FK
    }
    ohrm_skill {
        int_11 id PK
    }
    ohrm_subunit {
        int_6 id PK
    }
    ohrm_work_shift {
        int_11 id PK
    }
    ohrm_workspace_notification_registration_subunit {
        int_11 registration_id PK,FK
        int_11 subunit_id PK,FK
    }
    ohrm_workspace_notification_registration {
        int_11 id PK
    }
    hs_hr_country |o--o{ ohrm_operational_country : "country_code"
    hs_hr_country ||--o{ ohrm_location : "country_code"
    hs_hr_currency_type ||--o{ ohrm_pay_grade_currency : "currency_id"
    ohrm_job_title ||--o{ ohrm_job_specification_attachment : "job_title_id"
    ohrm_pay_grade ||--o{ ohrm_pay_grade_currency : "pay_grade_id"
    ohrm_subunit ||--o{ ohrm_workspace_notification_registration_subunit : "subunit_id"
    ohrm_workspace_notification_registration ||--o{ ohrm_workspace_notification_registration_subunit : "registration_id"
```

Standalone tables in this area (no declared FK in or out), 4: `hs_hr_pay_period`, `hs_hr_province`, `ohrm_membership`, `ohrm_organization_gen_info`.

## Leave

12 tables, 19 FK relationships, 3 referenced table(s) from other areas.

```mermaid
erDiagram
    direction LR
    ohrm_holiday {
        int_10__unsigned id PK
        int_10__unsigned operational_country_id FK
    }
    ohrm_leave {
        int_11 id PK
        int_10__unsigned leave_request_id FK
        int_10__unsigned leave_type_id FK
    }
    ohrm_leave_comment {
        int_11 id PK
        int_11 leave_id FK
        int_10 created_by_id FK
        int_7 created_by_emp_number FK
    }
    ohrm_leave_entitlement {
        int_10__unsigned id PK
        int_7 emp_number FK
        int_10__unsigned leave_type_id FK
        int_10__unsigned entitlement_type FK
        int_10 created_by_id FK
    }
    ohrm_leave_entitlement_type {
        int_10__unsigned id PK
    }
    ohrm_leave_leave_entitlement {
        int_11 id PK
        int_11 leave_id FK
        int_10__unsigned entitlement_id FK
    }
    ohrm_leave_request {
        int_10__unsigned id PK
        int_10__unsigned leave_type_id FK
        int_7 emp_number FK
    }
    ohrm_leave_request_comment {
        int_11 id PK
        int_10__unsigned leave_request_id FK
        int_10 created_by_id FK
        int_7 created_by_emp_number FK
    }
    ohrm_leave_type {
        int_10__unsigned id PK
        int_10__unsigned operational_country_id FK
    }
    ohrm_work_week {
        int_10__unsigned id PK
        int_10__unsigned operational_country_id FK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    ohrm_operational_country {
        int_10__unsigned id PK
    }
    ohrm_user {
        int_10 id PK
    }
    hs_hr_employee |o--o{ ohrm_leave_comment : "created_by_emp_number"
    hs_hr_employee |o--o{ ohrm_leave_request_comment : "created_by_emp_number"
    hs_hr_employee ||--o{ ohrm_leave_entitlement : "emp_number"
    hs_hr_employee ||--o{ ohrm_leave_request : "emp_number"
    ohrm_leave ||--o{ ohrm_leave_comment : "leave_id"
    ohrm_leave ||--o{ ohrm_leave_leave_entitlement : "leave_id"
    ohrm_leave_entitlement ||--o{ ohrm_leave_leave_entitlement : "entitlement_id"
    ohrm_leave_entitlement_type ||--o{ ohrm_leave_entitlement : "entitlement_type"
    ohrm_leave_request ||--o{ ohrm_leave : "leave_request_id"
    ohrm_leave_request ||--o{ ohrm_leave_request_comment : "leave_request_id"
    ohrm_leave_type ||--o{ ohrm_leave : "leave_type_id"
    ohrm_leave_type ||--o{ ohrm_leave_entitlement : "leave_type_id"
    ohrm_leave_type ||--o{ ohrm_leave_request : "leave_type_id"
    ohrm_operational_country |o--o{ ohrm_holiday : "operational_country_id"
    ohrm_operational_country |o--o{ ohrm_leave_type : "operational_country_id"
    ohrm_operational_country |o--o{ ohrm_work_week : "operational_country_id"
    ohrm_user |o--o{ ohrm_leave_comment : "created_by_id"
    ohrm_user |o--o{ ohrm_leave_entitlement : "created_by_id"
    ohrm_user |o--o{ ohrm_leave_request_comment : "created_by_id"
```

Standalone tables in this area (no declared FK in or out), 2: `ohrm_leave_period_history`, `ohrm_leave_status`.

## Recruitment

9 tables, 16 FK relationships, 2 referenced table(s) from other areas.

```mermaid
erDiagram
    ohrm_job_candidate {
        int_11 id PK
        int_13 added_person FK
    }
    ohrm_job_candidate_attachment {
        int_13 id PK
        int_13 candidate_id FK
    }
    ohrm_job_candidate_history {
        int_13 id PK
        int_13 candidate_id FK
        int_13 vacancy_id FK
        int_13 interview_id FK
        int_13 performed_by FK
    }
    ohrm_job_candidate_vacancy {
        int_13 candidate_id PK,FK
        int_13 vacancy_id PK,FK
    }
    ohrm_job_interview {
        int_13 id PK
        int_13 candidate_vacancy_id FK
        int_13 candidate_id FK
    }
    ohrm_job_interview_attachment {
        int_13 id PK
        int_13 interview_id FK
    }
    ohrm_job_interview_interviewer {
        int_13 interview_id PK,FK
        int_13 interviewer_id PK,FK
    }
    ohrm_job_vacancy {
        int_11 id PK
        int_4 job_title_code FK
        int_13 hiring_manager_id FK
    }
    ohrm_job_vacancy_attachment {
        int_13 id PK
        int_13 vacancy_id FK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    ohrm_job_title {
        int_13 id PK
    }
    hs_hr_employee |o--o{ ohrm_job_candidate : "added_person"
    hs_hr_employee |o--o{ ohrm_job_candidate_history : "performed_by"
    hs_hr_employee |o--o{ ohrm_job_vacancy : "hiring_manager_id"
    hs_hr_employee ||--o{ ohrm_job_interview_interviewer : "interviewer_id"
    ohrm_job_candidate |o--o{ ohrm_job_interview : "candidate_id"
    ohrm_job_candidate ||--o{ ohrm_job_candidate_attachment : "candidate_id"
    ohrm_job_candidate ||--o{ ohrm_job_candidate_history : "candidate_id"
    ohrm_job_candidate ||--o{ ohrm_job_candidate_vacancy : "candidate_id"
    ohrm_job_candidate_vacancy |o--o{ ohrm_job_interview : "candidate_vacancy_id"
    ohrm_job_interview |o--o{ ohrm_job_candidate_history : "interview_id"
    ohrm_job_interview ||--o{ ohrm_job_interview_attachment : "interview_id"
    ohrm_job_interview ||--o{ ohrm_job_interview_interviewer : "interview_id"
    ohrm_job_title ||--o{ ohrm_job_vacancy : "job_title_code"
    ohrm_job_vacancy |o--o{ ohrm_job_candidate_history : "vacancy_id"
    ohrm_job_vacancy ||--o{ ohrm_job_candidate_vacancy : "vacancy_id"
    ohrm_job_vacancy ||--o{ ohrm_job_vacancy_attachment : "vacancy_id"
```

## Time and attendance

8 tables, 4 FK relationships, 2 referenced table(s) from other areas.

```mermaid
erDiagram
    ohrm_project {
        int_11 project_id PK
    }
    ohrm_project_activity {
        int_11 activity_id PK
        int_11 project_id FK
    }
    ohrm_project_admin {
        int_11 project_id PK,FK
        int_11 emp_number PK,FK
    }
    ohrm_timesheet_action_log {
        bigint_20 timesheet_action_log_id PK
        int_11 performed_by FK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    ohrm_user {
        int_10 id PK
    }
    hs_hr_employee ||--o{ ohrm_project_admin : "emp_number"
    ohrm_project ||--o{ ohrm_project_activity : "project_id"
    ohrm_project ||--o{ ohrm_project_admin : "project_id"
    ohrm_user |o--o{ ohrm_timesheet_action_log : "performed_by"
```

Standalone tables in this area (no declared FK in or out), 4: `ohrm_attendance_record`, `ohrm_customer`, `ohrm_timesheet`, `ohrm_timesheet_item`.

## Buzz

8 tables, 12 FK relationships, 1 referenced table(s) from other areas.

```mermaid
erDiagram
    ohrm_buzz_comment {
        bigint_20 id PK
        bigint_20 share_id FK
        int_11 employee_number FK
    }
    ohrm_buzz_like_on_comment {
        bigint_20 id PK
        bigint_20 comment_id FK
        int_11 employee_number FK
    }
    ohrm_buzz_like_on_share {
        bigint_20 id PK
        bigint_20 share_id FK
        int_11 employee_number FK
    }
    ohrm_buzz_link {
        bigint_20 id PK
        bigint_20 post_id FK
    }
    ohrm_buzz_notification_metadata {
        int_11 emp_number PK,FK
    }
    ohrm_buzz_photo {
        bigint_20 id PK
        bigint_20 post_id FK
    }
    ohrm_buzz_post {
        bigint_20 id PK
        int_11 employee_number FK
    }
    ohrm_buzz_share {
        bigint_20 id PK
        bigint_20 post_id FK
        int_11 employee_number FK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    hs_hr_employee ||--o{ ohrm_buzz_comment : "employee_number"
    hs_hr_employee ||--o{ ohrm_buzz_like_on_comment : "employee_number"
    hs_hr_employee ||--o{ ohrm_buzz_like_on_share : "employee_number"
    hs_hr_employee ||--o{ ohrm_buzz_post : "employee_number"
    hs_hr_employee ||--o{ ohrm_buzz_share : "employee_number"
    hs_hr_employee ||--o| ohrm_buzz_notification_metadata : "emp_number"
    ohrm_buzz_comment ||--o{ ohrm_buzz_like_on_comment : "comment_id"
    ohrm_buzz_post ||--o{ ohrm_buzz_link : "post_id"
    ohrm_buzz_post ||--o{ ohrm_buzz_photo : "post_id"
    ohrm_buzz_post ||--o{ ohrm_buzz_share : "post_id"
    ohrm_buzz_share ||--o{ ohrm_buzz_comment : "share_id"
    ohrm_buzz_share ||--o{ ohrm_buzz_like_on_share : "share_id"
```

## Performance

8 tables, 12 FK relationships, 3 referenced table(s) from other areas.

```mermaid
erDiagram
    ohrm_kpi {
        bigint_20 id PK
        int_13 job_title_code FK
    }
    ohrm_performance_review {
        int_7 id PK
        int_7 employee_number FK
    }
    ohrm_performance_track {
        int_11 id PK
        int_7 emp_number FK
        int_11 added_by FK
    }
    ohrm_performance_tracker_log {
        int_11 id PK
        int_11 performance_track_id FK
        int_7 reviewer_id FK
        int_10 user_id FK
    }
    ohrm_performance_tracker_reviewer {
        int_11 id PK
        int_11 performance_track_id FK
        int_7 reviewer_id FK
    }
    ohrm_reviewer {
        int_7 id PK
        int_7 review_id FK
    }
    ohrm_reviewer_rating {
        int_11 id PK
        int_7 review_id FK
        int_7 reviewer_id FK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    ohrm_job_title {
        int_13 id PK
    }
    ohrm_user {
        int_10 id PK
    }
    hs_hr_employee |o--o{ ohrm_performance_review : "employee_number"
    hs_hr_employee |o--o{ ohrm_performance_track : "added_by"
    hs_hr_employee |o--o{ ohrm_performance_tracker_log : "reviewer_id"
    hs_hr_employee ||--o{ ohrm_performance_track : "emp_number"
    hs_hr_employee ||--o{ ohrm_performance_tracker_reviewer : "reviewer_id"
    ohrm_job_title ||--o{ ohrm_kpi : "job_title_code"
    ohrm_performance_review |o--o{ ohrm_reviewer : "review_id"
    ohrm_performance_review |o--o{ ohrm_reviewer_rating : "review_id"
    ohrm_performance_track |o--o{ ohrm_performance_tracker_log : "performance_track_id"
    ohrm_performance_track ||--o{ ohrm_performance_tracker_reviewer : "performance_track_id"
    ohrm_reviewer ||--o{ ohrm_reviewer_rating : "reviewer_id"
    ohrm_user |o--o{ ohrm_performance_tracker_log : "user_id"
```

Standalone tables in this area (no declared FK in or out), 1: `ohrm_reviewer_group`.

## Claims

5 tables, 10 FK relationships, 3 referenced table(s) from other areas.

```mermaid
erDiagram
    ohrm_claim_attachment {
        int_11 request_id PK,FK
        bigint_20 eattach_id PK
        int_11 attached_by FK
    }
    ohrm_claim_event {
        int_11 id PK
        int_11 added_by FK
    }
    ohrm_claim_request {
        int_11 id PK
        int_11 emp_number FK
        int_11 added_by FK
        int_11 event_type_id FK
        varchar_3 currency_id FK
    }
    ohrm_expense {
        int_11 id PK
        int_11 expense_type_id FK
        int_11 request_id FK
    }
    ohrm_expense_type {
        int_11 id PK
        int_11 added_by FK
    }
    hs_hr_currency_type {
        varchar_3 currency_id PK
    }
    hs_hr_employee {
        int_11 emp_number PK
    }
    ohrm_user {
        int_10 id PK
    }
    hs_hr_currency_type ||--o{ ohrm_claim_request : "currency_id"
    hs_hr_employee |o--o{ ohrm_claim_attachment : "attached_by"
    hs_hr_employee |o--o{ ohrm_claim_request : "emp_number"
    ohrm_claim_event |o--o{ ohrm_claim_request : "event_type_id"
    ohrm_claim_request |o--o{ ohrm_expense : "request_id"
    ohrm_claim_request ||--o{ ohrm_claim_attachment : "request_id"
    ohrm_expense_type |o--o{ ohrm_expense : "expense_type_id"
    ohrm_user |o--o{ ohrm_claim_event : "added_by"
    ohrm_user |o--o{ ohrm_claim_request : "added_by"
    ohrm_user |o--o{ ohrm_expense_type : "added_by"
```
