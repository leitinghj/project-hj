// 仅用于在没有 NestJS 依赖的示例仓库中做编译检查的本地声明。
declare const process: { env: Record<string, string | undefined> };

declare module '@nestjs/common' {
  export function Injectable(): ClassDecorator;
  export function Controller(path?: string): ClassDecorator;
  export function Post(path?: string): MethodDecorator;
  export function Body(): ParameterDecorator;
  export class BadGatewayException extends Error {
    constructor(message?: string);
  }
}