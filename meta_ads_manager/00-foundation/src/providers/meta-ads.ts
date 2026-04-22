import type { Env } from '../config/env.js';

export class MetaAdsProvider {
  constructor(private readonly env: Env) {}

  get isConfigured() {
    return Boolean(this.env.META_ADS_APP_ID && this.env.META_ADS_APP_SECRET && this.env.META_ADS_ACCESS_TOKEN && this.env.META_ADS_AD_ACCOUNT_ID);
  }

  get baseUrl() {
    return `https://graph.facebook.com/${this.env.META_ADS_API_VERSION}`;
  }

  async request(path: string, init: RequestInit = {}) {
    if (!this.isConfigured) throw new Error('Meta Ads provider is not configured');
    const url = new URL(`${this.baseUrl}/${path.replace(/^\/+/, '')}`);
    url.searchParams.set('access_token', this.env.META_ADS_ACCESS_TOKEN!);
    const response = await fetch(url, {
      ...init,
      headers: { 'content-type': 'application/json', ...(init.headers ?? {}) },
    });
    if (!response.ok) {
      throw new Error(`Meta Ads request failed: ${response.status} ${await response.text()}`);
    }
    return response.json();
  }

  async getAdAccountSummary(adAccountId = this.env.META_ADS_AD_ACCOUNT_ID!) {
    return this.request(`${adAccountId}`, { method: 'GET' });
  }
}
