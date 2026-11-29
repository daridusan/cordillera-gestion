import assert from "node:assert/strict";
import test from "node:test";
import { responder } from "../src/servidor.ts";

test("publica las operaciones de Cordillera", () => {
  const respuesta = responder({ id: 1, method: "tools/list" });
  assert.ok(respuesta && "result" in respuesta);
});

test("rechaza herramientas inexistentes", () => {
  const respuesta = responder({ id: 2, method: "tools/call", params: { name: "otra" } });
  assert.ok(respuesta && "error" in respuesta);
});

