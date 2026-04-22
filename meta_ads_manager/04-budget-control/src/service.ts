import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import type { BudgetMutationSchema } from './schemas.js';

export class BudgetControlService {
  constructor(private readonly env: any, private readonly logger: any, private readonly audit: AuditTrail) {}

  async health() {
    return { module: '04-budget-control', ready: true, description: 'Budget detection and mutation' };
  }

  async execute(input: BudgetMutationSchema) {
    await this.audit.log({
      actorType: 'system',
      actorId: 'module:04-budget-control',
      operation: 'sync',
      resource: 'budget-control',
      resourceId: input.targetId ?? input.adAccountId,
      module: '04-budget-control',
      payload: input,
    });

    return {
      module: '04-budget-control',
      accepted: true,
      summary: 'budget detection and mutation flows with safe guardrails and serialized writes',
      input,
      needsProviderIntegration: true,
    };
  }
}
