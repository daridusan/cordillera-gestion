import { createInterface } from "node:readline";
import { herramientas } from "./herramientas/catalogo.ts";

type Solicitud = {
  id?: string | number;
  method: string;
  params?: { name?: string; arguments?: Record<string, unknown> };
};

export function responder(solicitud: Solicitud) {
  const { id, method, params } = solicitud;
  if (id === undefined) return;
  const base = { jsonrpc: "2.0", id };
  if (method === "initialize") {
    return { ...base, result: {
      protocolVersion: "2024-11-05",
      capabilities: { tools: {} },
      serverInfo: { name: "cordillera-operaciones", version: "0.1.0" },
    } };
  }
  if (method === "ping") return { ...base, result: {} };
  if (method === "tools/list") {
    return { ...base, result: { tools: herramientas.map(({ name, description }) => ({
      name, description, inputSchema: {
        type: "object", properties: { valor: { type: "string", maxLength: 120 } },
        required: ["valor"], additionalProperties: false,
      },
    })) } };
  }
  if (method === "tools/call") {
    const herramienta = herramientas.find(({ name }) => name === params?.name);
    const valor = params?.arguments?.valor;
    if (herramienta && typeof valor === "string" && valor.length <= 120) {
      return { ...base, result: { content: [
        { type: "text", text: JSON.stringify(herramienta.operar(valor)) },
      ] } };
    }
    return { ...base, error: { code: -32602, message: "Argumentos inválidos" } };
  }
  return { ...base, error: { code: -32601, message: "Método desconocido" } };
}

if (process.argv[1] && new URL(import.meta.url).pathname.endsWith("/src/servidor.ts")
    && /(?:^|[\\/])servidor\.ts$/.test(process.argv[1])) {
  for await (const linea of createInterface({ input: process.stdin })) {
    let respuesta;
    try {
      respuesta = responder(JSON.parse(linea));
    } catch {
      respuesta = { jsonrpc: "2.0", id: null, error: { code: -32600, message: "Solicitud inválida" } };
    }
    if (respuesta) process.stdout.write(JSON.stringify(respuesta) + "\n");
  }
}

