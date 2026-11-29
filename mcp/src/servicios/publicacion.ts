import { admite, normalizar, rechazado } from "../dominio/publicacion.ts";
import { registrar } from "../infraestructura/planes.ts";

function preparar(perfil: string) {
  return registrar({ familia: "publicacion", opcion: perfil });
}

export function previsualizar(entrada: string) {
  const perfil = normalizar(entrada);
  return preparar(perfil);
}

export function confirmar(entrada: string) {
  const perfil = normalizar(entrada);
  if (!admite(perfil)) return rechazado();
  return preparar(perfil);
}
