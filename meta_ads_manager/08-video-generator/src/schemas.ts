import { z } from 'zod';

export const videoGenerationRequestSchema = z.object({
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

export type VideoGenerationRequestSchema = z.infer<typeof videoGenerationRequestSchema>;

export const videoProviderPlanSchema = z.object({ provider: z.string(), capability: z.array(z.string()), notes: z.string().optional() });
export type VideoProviderPlan = z.infer<typeof videoProviderPlanSchema>;
