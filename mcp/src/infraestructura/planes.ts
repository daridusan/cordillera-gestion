export type Plan = Readonly<{
  familia: string;
  opcion: string;
}>;

export function registrar(plan: Plan) {
  return {
    familia: plan.familia,
    estado: plan.opcion ? "preparado" : "sin_opcion",
  };
}
