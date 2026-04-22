import pino from 'pino';
import type { Env } from './env.js';

export function createLogger(env: Env) {
  const isDev = env.APP_ENV === 'development';

  return pino({
    name: env.APP_NAME,
    level: isDev ? 'debug' : 'info',
    transport: isDev
      ? {
          target: 'pino-pretty',
          options: {
            colorize: true,
            translateTime: 'SYS:standard',
            ignore: 'pid,hostname',
          },
        }
      : undefined,
  });
}

export type AppLogger = ReturnType<typeof createLogger>;
