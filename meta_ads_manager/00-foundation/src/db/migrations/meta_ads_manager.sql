-- Migration: 001_initial_schema
-- Description: Core tables — audit_log, job_state, credential_state

CREATE TYPE job_status AS ENUM ('pending', 'running', 'completed', 'failed', 'cancelled');
CREATE TYPE actor_type AS ENUM ('user', 'system', 'api_key', 'webhook', 'cron');
CREATE TYPE operation AS ENUM (
  'create', 'update', 'delete', 'submit', 'approve', 'reject',
  'start', 'stop', 'pause', 'resume', 'sync', 'retry'
);

CREATE TABLE IF NOT EXISTS audit_log (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  trace_id TEXT NOT NULL DEFAULT nanoid(),
  timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  actor_type actor_type NOT NULL,
  actor_id TEXT NOT NULL,
  actor_label TEXT,
  operation operation NOT NULL,
  resource TEXT NOT NULL,
  resource_id TEXT NOT NULL,
  module TEXT NOT NULL,
  payload JSONB NOT NULL DEFAULT '{}',
  diff JSONB,
  result JSONB,
  status TEXT NOT NULL DEFAULT 'ok',
  meta JSONB
);

CREATE INDEX idx_audit_log_resource ON audit_log (resource, resource_id);
CREATE INDEX idx_audit_log_actor ON audit_log (actor_id);
CREATE INDEX idx_audit_log_timestamp ON audit_log (timestamp DESC);

CREATE TABLE IF NOT EXISTS job_state (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  job_id TEXT NOT NULL UNIQUE,
  status job_status NOT NULL,
  input JSONB DEFAULT '{}',
  output JSONB,
  error JSONB,
  run_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  started_at TIMESTAMPTZ,
  completed_at TIMESTAMPTZ,
  created_by TEXT,
  meta JSONB
);

CREATE INDEX idx_job_state_status ON job_state (status);
CREATE INDEX idx_job_state_name ON job_state (name);

CREATE TABLE IF NOT EXISTS credential_state (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  provider TEXT NOT NULL,
  credential_key TEXT NOT NULL UNIQUE,
  label TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'unknown',
  last_validated_at TIMESTAMPTZ,
  last_used_at TIMESTAMPTZ,
  expires_at TIMESTAMPTZ,
  meta JSONB
);

CREATE INDEX idx_credential_state_provider ON credential_state (provider);
