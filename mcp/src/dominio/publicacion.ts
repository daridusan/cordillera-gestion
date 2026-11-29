const opciones = new Set(['borrador',  'estable']);

export function normalizar(valor: string): string {
  return valor.trim().toLowerCase();
}

export function admite(valor: string): boolean {
  return opciones.has(valor);
}

export function rechazado() {
  return { familia: "publicacion", estado: "opcion_desconocida" };
}
