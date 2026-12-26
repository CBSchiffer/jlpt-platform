-- Separate approval required. Use only the dedicated JLPT API service profile.
-- Expect the exact target and role. Review inherited PUBLIC grants separately.
USE SECONDARY ROLES NONE;
SELECT CURRENT_ORGANIZATION_NAME(), CURRENT_ACCOUNT_NAME(), CURRENT_ACCOUNT(),
       CURRENT_REGION(), CURRENT_ROLE(), CURRENT_DATABASE(), CURRENT_SCHEMA(),
       CURRENT_WAREHOUSE();
SHOW GRANTS TO ROLE JLPT_API;
