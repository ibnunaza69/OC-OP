import { z } from 'zod';

export const adsAnalysisQuerySchema = z.object({
  adAccountId: z.string().min(1),
  targetId: z.string().optional(),
  level: z.enum(['account','campaign','adset','ad']).default('campaign'),
  name: z.string().optional(),
  objective: z.string().optional(),
  datePreset: z.enum(['today','yesterday','last_7d','last_30d','this_month']).optional(),
  since: z.string().optional(),
  until: z.string().optional(),
  status: z.string().optional(),
  payload: z.record(z.unknown()).default({}),
});

export type AdsAnalysisQuerySchema = z.infer<typeof adsAnalysisQuerySchema>;

export const insightSnapshotSchema = z.object({
  entityId: z.string(),
  level: z.enum(['campaign','adset','ad']),
  spend: z.number().nonnegative(),
  impressions: z.number().int().nonnegative(),
  clicks: z.number().int().nonnegative(),
  reach: z.number().int().nonnegative().optional(),
  purchases: z.number().nonnegative().default(0),
  revenue: z.number().nonnegative().default(0),
  cpc: z.number().nonnegative().default(0),
  ctr: z.number().nonnegative().default(0),
  cpa: z.number().nonnegative().default(0),
});
export type InsightSnapshot = z.infer<typeof insightSnapshotSchema>;
