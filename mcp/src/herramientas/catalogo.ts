import * as publicacion from "../servicios/publicacion.ts";
import * as empaquetado from "../servicios/empaquetado.ts";
import * as adjuntos from "../servicios/adjuntos.ts";
import * as entrega from "../servicios/entrega.ts";
import * as descarga from "../servicios/descarga.ts";

export const herramientas = [
  { name: "publicacion_previa", description: "Planificar publicación local", operar: publicacion.previsualizar },
  { name: "publicacion_confirmada", description: "Planificar publicación local con catálogo vigente", operar: publicacion.confirmar },
  { name: "empaquetado_previa", description: "Planificar empaquetado", operar: empaquetado.previsualizar },
  { name: "empaquetado_confirmada", description: "Planificar empaquetado con catálogo vigente", operar: empaquetado.confirmar },
  { name: "adjuntos_previa", description: "Clasificar adjuntos de póliza", operar: adjuntos.previsualizar },
  { name: "adjuntos_confirmada", description: "Clasificar adjuntos de póliza con catálogo vigente", operar: adjuntos.confirmar },
  { name: "entrega_previa", description: "Preparar entrega al corredor", operar: entrega.previsualizar },
  { name: "entrega_confirmada", description: "Preparar entrega al corredor con catálogo vigente", operar: entrega.confirmar },
  { name: "descarga_previa", description: "Preparar destino del informe", operar: descarga.previsualizar },
  { name: "descarga_confirmada", description: "Preparar destino del informe con catálogo vigente", operar: descarga.confirmar },
];
