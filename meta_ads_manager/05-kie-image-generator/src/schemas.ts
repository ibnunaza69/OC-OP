import { z } from 'zod';

export const kieImageJobRequestSchema = z.object({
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

export type KieImageJobRequestSchema = z.infer<typeof kieImageJobRequestSchema>;

export const imageAssetSchema = z.object({ id: z.string(), url: z.string().url(), prompt: z.string(), expiresAt: z.string().optional() });
export type ImageAsset = z.infer<typeof imageAssetSchema>;
