WORKERS = """CREATE TABLE IF NOT EXISTS workers(
            telegram_id BIGINT NOT NULL UNIQUE,
            name VARCHAR(100) NOT NULL,
            username VARCHAR(100),
            team_name VARCHAR(20) NOT NULL,
            web_view_url TEXT NOT NULL);"""

BUILD_KEYS = """CREATE TABLE IF NOT EXISTS build_keys(
            value VARCHAR(7) NOT NULL UNIQUE,
            country_name VARCHAR(4) NOT NULL,
            worker_telegram_id BIGINT NOT NULL);"""

CLIENTS = """CREATE TABLE IF NOT EXISTS clients(
            client_id INTEGER NOT NULL UNIQUE,
            build_key_value VARCHAR(7) NOT NULL,
            build_version VARCHAR(4) NOT NULL,
            country_name VARCHAR(4) NOT NULL,
            phone_number VARCHAR(20));"""

TEAM_CONFIGS = """CREATE TABLE IF NOT EXISTS team_configs(
            name VARCHAR(20) NOT NULL,
            config JSONB NOT NULL);"""

PUSH_BLACKLISTS = """CREATE TABLE IF NOT EXISTS push_blacklists(
            team_name VARCHAR(20) NOT NULL,
            packages TEXT[] NOT NULL);"""

COUNTRIES = """CREATE TABLE IF NOT EXISTS countries(
            name VARCHAR(4) NOT NULL);"""
