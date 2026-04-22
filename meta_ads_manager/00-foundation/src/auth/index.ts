import { z } from 'zod';

// ─── User & Session ───────────────────────────────────────────────────────────

export const userSchema = z.object({
  id: z.string(),
  email: z.string().email(),
  name: z.string(),
  role: z.enum(['owner', 'admin', 'operator', 'viewer']),
  createdAt: z.string().datetime().optional(),
});

export type User = z.infer<typeof userSchema>;

// ─── API Key ──────────────────────────────────────────────────────────────────

export const apiKeySchema = z.object({
  id: z.string(),
  label: z.string(),
  keyHash: z.string(), // sha256 of the actual key
  permissions: z.array(z.string()),
  createdBy: z.string(),
  createdAt: z.string().datetime(),
  lastUsedAt: z.string().datetime().optional(),
  expiresAt: z.string().datetime().optional(),
  isActive: z.boolean(),
});

export type ApiKey = z.infer<typeof apiKeySchema>;

// ─── JWT Payload ─────────────────────────────────────────────────────────────

export const jwtPayloadSchema = z.object({
  sub: z.string(), // user id
  email: z.string().email(),
  name: z.string(),
  role: z.enum(['owner', 'admin', 'operator', 'viewer']),
  type: z.enum(['user', 'api_key']),
  iat: z.number(),
  exp: z.number(),
});

export type JwtPayload = z.infer<typeof jwtPayloadSchema>;

// ─── Permission helpers ──────────────────────────────────────────────────────

export const PERMISSIONS = {
  CAMPAIGN_CREATE: 'campaign:create',
  CAMPAIGN_READ: 'campaign:read',
  CAMPAIGN_UPDATE: 'campaign:update',
  CAMPAIGN_DELETE: 'campaign:delete',
  AD_SET_CREATE: 'adset:create',
  AD_SET_READ: 'adset:read',
  AD_SET_UPDATE: 'adset:update',
  AD_SET_DELETE: 'adset:delete',
  AD_CREATE: 'ad:create',
  AD_READ: 'ad:read',
  AD_UPDATE: 'ad:update',
  AD_DELETE: 'ad:delete',
  BUDGET_READ: 'budget:read',
  BUDGET_WRITE: 'budget:write',
  ANALYTICS_READ: 'analytics:read',
  IMAGE_GENERATE: 'image:generate',
  VIDEO_GENERATE: 'video:generate',
  COPY_WRITE: 'copy:write',
  RULES_READ: 'rules:read',
  RULES_WRITE: 'rules:write',
} as const;

export type Permission = (typeof PERMISSIONS)[keyof typeof PERMISSIONS];

export const ROLE_PERMISSIONS: Record<string, Permission[]> = {
  owner: Object.values(PERMISSIONS),
  admin: [
    PERMISSIONS.CAMPAIGN_CREATE, PERMISSIONS.CAMPAIGN_READ, PERMISSIONS.CAMPAIGN_UPDATE, PERMISSIONS.CAMPAIGN_DELETE,
    PERMISSIONS.AD_SET_CREATE, PERMISSIONS.AD_SET_READ, PERMISSIONS.AD_SET_UPDATE, PERMISSIONS.AD_SET_DELETE,
    PERMISSIONS.AD_CREATE, PERMISSIONS.AD_READ, PERMISSIONS.AD_UPDATE, PERMISSIONS.AD_DELETE,
    PERMISSIONS.BUDGET_READ, PERMISSIONS.BUDGET_WRITE,
    PERMISSIONS.ANALYTICS_READ,
    PERMISSIONS.IMAGE_GENERATE, PERMISSIONS.VIDEO_GENERATE, PERMISSIONS.COPY_WRITE,
    PERMISSIONS.RULES_READ, PERMISSIONS.RULES_WRITE,
  ],
  operator: [
    PERMISSIONS.CAMPAIGN_READ, PERMISSIONS.CAMPAIGN_UPDATE,
    PERMISSIONS.AD_SET_READ, PERMISSIONS.AD_SET_UPDATE,
    PERMISSIONS.AD_READ, PERMISSIONS.AD_UPDATE,
    PERMISSIONS.BUDGET_READ,
    PERMISSIONS.ANALYTICS_READ,
    PERMISSIONS.IMAGE_GENERATE,
    PERMISSIONS.COPY_WRITE,
    PERMISSIONS.RULES_READ,
  ],
  viewer: [
    PERMISSIONS.CAMPAIGN_READ,
    PERMISSIONS.AD_SET_READ,
    PERMISSIONS.AD_READ,
    PERMISSIONS.BUDGET_READ,
    PERMISSIONS.ANALYTICS_READ,
    PERMISSIONS.RULES_READ,
  ],
};
