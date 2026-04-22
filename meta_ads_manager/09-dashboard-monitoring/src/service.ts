import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import type { DashboardQuerySchema } from './schemas.js';

export class DashboardMonitoringService {
  constructor(private readonly env: any, private readonly logger: any, private readonly audit: AuditTrail) {}

  async health() {
    return { module: '09-dashboard-monitoring', ready: true, description: 'Internal dashboard and monitoring' };
  }

  async execute(input: DashboardQuerySchema) {
    await this.audit.log({
      actorType: 'system',
      actorId: 'module:09-dashboard-monitoring',
      operation: 'sync',
      resource: 'dashboard',
      resourceId: input.targetId ?? input.adAccountId,
      module: '09-dashboard-monitoring',
      payload: input,
    });

    return {
      module: '09-dashboard-monitoring',
      accepted: true,
      summary: 'dashboard, campaign explorer, creative library, workflow explorer, settings, monitoring',
      input,
      needsProviderIntegration: true,
    };
  }
}
