const opciones = new Set(['referencia',  'ramo']);

export function normalizar(valor: string): string {
  return valor.trim().toLowerCase();
}

export function admite(valor: string): boolean {
  return opciones.has(valor);
}

export function rechazado() {
  return { familia: "proyeccion", estado: "opcion_desconocida" };
}
