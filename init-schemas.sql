-- Create schemas for each microservice
CREATE SCHEMA IF NOT EXISTS auth_schema;
CREATE SCHEMA IF NOT EXISTS location_schema;
CREATE SCHEMA IF NOT EXISTS profile_schema;
CREATE SCHEMA IF NOT EXISTS ride_schema;
CREATE SCHEMA IF NOT EXISTS notification_schema;

-- Grant privileges (adjust as needed)
GRANT ALL PRIVILEGES ON SCHEMA auth_schema TO postgres;
GRANT ALL PRIVILEGES ON SCHEMA location_schema TO postgres;
GRANT ALL PRIVILEGES ON SCHEMA profile_schema TO postgres;
GRANT ALL PRIVILEGES ON SCHEMA ride_schema TO postgres;
GRANT ALL PRIVILEGES ON SCHEMA notification_schema TO postgres;