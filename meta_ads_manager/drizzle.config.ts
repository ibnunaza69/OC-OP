import { defineConfig } from 'drizzle-kit';

export default defineConfig({
  schema: './00-foundation/src/db/schema.ts',
  out: './00-foundation/src/db/migrations',
  dialect: 'postgresql',
  dbCredentials: {
    url: process.env.DATABASE_URL!,
  },
});
