const opciones = new Set(['normal',  'resumen']);

export function normalizar(valor: string): string {
  return valor.trim().toLowerCase();
}

export function admite(valor: string): boolean {
  return opciones.has(valor);
}

export function rechazado() {
  return { familia: "empaquetado", estado: "opcion_desconocida" };
}
