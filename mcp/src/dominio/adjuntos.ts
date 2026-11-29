const opciones = new Set(['pendientes',  'archivados']);

export function normalizar(valor: string): string {
  return valor.trim().toLowerCase();
}

export function admite(valor: string): boolean {
  return opciones.has(valor);
}

export function rechazado() {
  return { familia: "archivo", estado: "opcion_desconocida" };
}
