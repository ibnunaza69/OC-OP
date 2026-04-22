import { z } from 'zod';

const envSchema = z.object({
  APP_ENV: z.enum(['development', 'production', 'test']).default('development'),
  APP_NAME: z.string().default('meta-ads-manager'),
  APP_PORT: z.coerce.number().int().min(1).max(65535).default(3000),
  APP_HOST: z.string().default('0.0.0.0'),

  DATABASE_URL: z.string().url(),

  META_ADS_API_VERSION: z.string().default('v21.0'),
  META_ADS_APP_ID: z.string().optional(),
  META_ADS_APP_SECRET: z.string().optional(),
  META_ADS_ACCESS_TOKEN: z.string().optional(),
  META_ADS_AD_ACCOUNT_ID: z.string().startsWith('act_').optional(),

  KIE_IMAGE_API_URL: z.string().url().default('https://api.kie.ai/v1'),
  KIE_IMAGE_API_KEY: z.string().optional(),
  KIE_IMAGE_WEBHOOK_SECRET: z.string().optional(),

  JWT_SECRET: z.string().min(32),
  JWT_EXPIRES_IN: z.string().default('7d'),

  CADDY_ADMIN_URL: z.string().url().default('http://localhost:2019'),

  PQ_DEBUG: z.coerce.number().int().min(0).max(1).default(0),
  REDIS_URL: z.string().url().optional(),
});

export type Env = z.infer<typeof envSchema>;

let _env: Env | null = null;

export function loadEnv(): Env {
  if (_env) return _env;

  const result = envSchema.safeParse(process.env);
  if (!result.success) {
    const issues = result.error.issues
      .map((i) => `  - ${i.path.join('.')}: ${i.message}`)
      .join('\n');
    throw new Error(`Invalid environment:\n${issues}`);
  }

  _env = result.data;
  return _env;
}

export function getEnv(): Env {
  if (!_env) return loadEnv();
  return _env;
}
