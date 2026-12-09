import 'reflect-metadata';
import { NestFactory } from '@nestjs/core';
import { AppModule } from './app.module';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);
  app.enableCors();
  app.setGlobalPrefix('api');
  const port = Number(process.env.PORT || 3001);
  await app.listen(port);
  console.log(`[crosscheck-api] listening on http://127.0.0.1:${port}/api`);
  console.log(`[crosscheck-api] engine: ${process.env.RULE_ENGINE_URL || 'http://127.0.0.1:8090'}`);
}

bootstrap();