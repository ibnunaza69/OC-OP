import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import type { AdsAnalysisQuerySchema } from './schemas.js';

export class AdsAnalysisService {
  constructor(private readonly env: any, private readonly logger: any, private readonly audit: AuditTrail) {}

  async health() {
    return { module: '02-ads-analysis', ready: true, description: 'Insights ingestion and analytics' };
  }

  async execute(input: AdsAnalysisQuerySchema) {
    await this.audit.log({
      actorType: 'system',
      actorId: 'module:02-ads-analysis',
      operation: 'sync',
      resource: 'analysis',
      resourceId: input.targetId ?? input.adAccountId,
      module: '02-ads-analysis',
      payload: input,
    });

    return {
      module: '02-ads-analysis',
      accepted: true,
      summary: 'insights ingestion, snapshot analytics, compare windows, recommendations, reporting support',
      input,
      needsProviderIntegration: true,
    };
  }
}

export function summarizeSnapshots(current: Array<{ spend:number; clicks:number; impressions:number; purchases?:number; revenue?:number }>) {
  const totals = current.reduce((acc, row) => ({
    spend: acc.spend + row.spend,
    clicks: acc.clicks + row.clicks,
    impressions: acc.impressions + row.impressions,
    purchases: (acc.purchases ?? 0) + (row.purchases ?? 0),
    revenue: (acc.revenue ?? 0) + (row.revenue ?? 0),
  }), { spend:0, clicks:0, impressions:0, purchases:0, revenue:0 });
  const ctr = totals.impressions ? totals.clicks / totals.impressions : 0;
  const cpc = totals.clicks ? totals.spend / totals.clicks : 0;
  const roas = totals.spend ? (totals.revenue ?? 0) / totals.spend : 0;
  const cpa = totals.purchases ? totals.spend / totals.purchases : 0;
  const recommendation = roas >= 2 ? 'scale cautiously' : totals.clicks < 20 ? 'collect more data' : 'review targeting/creative';
  return { totals, ctr, cpc, roas, cpa, recommendation };
}
