import type { Env } from '../config/env.js';

export class KieImageProvider {
  constructor(private readonly env: Env) {}

  get isConfigured() {
    return Boolean(this.env.KIE_IMAGE_API_KEY);
  }

  async request(path: string, init: RequestInit = {}) {
    if (!this.isConfigured) throw new Error('KIE Image provider is not configured');
    const response = await fetch(`${this.env.KIE_IMAGE_API_URL}/${path.replace(/^\/+/, '')}`, {
      ...init,
      headers: {
        authorization: `Bearer ${this.env.KIE_IMAGE_API_KEY}`,
        'content-type': 'application/json',
        ...(init.headers ?? {}),
      },
    });
    if (!response.ok) throw new Error(`KIE Image request failed: ${response.status} ${await response.text()}`);
    return response.json();
  }

  async createImageJob(payload: Record<string, unknown>) {
    return this.request('images/generate', { method: 'POST', body: JSON.stringify(payload) });
  }
}
