import { z } from 'zod';

// ─── Meta Ads ─────────────────────────────────────────────────────────────────

export const metaAdAccountSchema = z.object({
  accountId: z.string(),
  name: z.string(),
  accountStatus: z.number(),
  currency: z.string(),
  timezoneName: z.string(),
  dailyBudget: z.number().optional(),
  lifetimeBudget: z.number().optional(),
});

export type MetaAdAccount = z.infer<typeof metaAdAccountSchema>;

export const metaCampaignSchema = z.object({
  id: z.string(),
  name: z.string(),
  objective: z.string(),
  status: z.enum(['ACTIVE', 'PAUSED', 'DELETED', 'ARCHIVED']),
  budgetRemaining: z.number().optional(),
  dailyBudget: z.number().optional(),
  startTime: z.string().optional(),
  stopTime: z.string().optional(),
});

export type MetaCampaign = z.infer<typeof metaCampaignSchema>;

export const metaAdSetSchema = z.object({
  id: z.string(),
  campaignId: z.string(),
  name: z.string(),
  status: z.enum(['ACTIVE', 'PAUSED', 'DELETED', 'ARCHIVED']),
  dailyBudget: z.number().optional(),
  schedulingType: z.string().optional(),
  targeting: z.record(z.unknown()).optional(),
});

export type MetaAdSet = z.infer<typeof metaAdSetSchema>;

export const metaAdSchema = z.object({
  id: z.string(),
  adSetId: z.string(),
  name: z.string(),
  status: z.enum(['ACTIVE', 'PAUSED', 'DELETED', 'ARCHIVED']),
  creative: z.record(z.unknown()).optional(),
});

export type MetaAd = z.infer<typeof metaAdSchema>;

// ─── KIE Image ────────────────────────────────────────────────────────────────

export const kieImageGenerateSchema = z.object({
  prompt: z.string().min(1).max(2000),
  width: z.number().int().min(256).max(2048).default(1024),
  height: z.number().int().min(256).max(2048).default(1024),
  model: z.string().optional(),
  numImages: z.number().int().min(1).max(4).default(1),
  style: z.string().optional(),
});

export type KieImageGenerate = z.infer<typeof kieImageGenerateSchema>;

export const kieImageResultSchema = z.object({
  jobId: z.string(),
  status: z.enum(['pending', 'processing', 'completed', 'failed']),
  images: z.array(z.object({
    url: z.string().url(),
    width: z.number(),
    height: z.number(),
    revisedPrompt: z.string().optional(),
  })).optional(),
  error: z.string().optional(),
});

export type KieImageResult = z.infer<typeof kieImageResultSchema>;

// ─── Cross-module Job ─────────────────────────────────────────────────────────

export const jobInputSchema = z.object({
  module: z.string(),
  action: z.string(),
  params: z.record(z.unknown()),
  ownerId: z.string().optional(),
});

export type JobInput = z.infer<typeof jobInputSchema>;

// ─── Budget ───────────────────────────────────────────────────────────────────

export const budgetAlertSchema = z.object({
  campaignId: z.string(),
  adAccountId: z.string(),
  thresholdPercent: z.number().int().min(1).max(100),
  currentSpend: z.number(),
  budgetAmount: z.number(),
  alertedAt: z.string().datetime(),
});

export type BudgetAlert = z.infer<typeof budgetAlertSchema>;
