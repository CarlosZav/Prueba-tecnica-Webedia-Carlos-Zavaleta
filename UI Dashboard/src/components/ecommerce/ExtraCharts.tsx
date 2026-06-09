import { useEffect, useState } from "react";
// @ts-ignore
import Plot from "react-plotly.js";

export default function ExtraCharts() {
  const [catData, setCatData] = useState<any>(null);
  const [campData, setCampData] = useState<any>(null);

  useEffect(() => {
    // Carga de gráfico de categorías (Distribución de Ventas)
    fetch("/data/subplots_chart.json")
      .then((res) => res.json())
      .then((data) => setCatData(data))
      .catch((err) => console.error("Error al cargar categorías:", err));

    // Carga de gráfico de campañas (Participación / Cuota de Mercado)
    fetch("/data/market_share_chart.json")
      .then((res) => res.json())
      .then((data) => setCampData(data))
      .catch((err) => console.error("Error al cargar campañas:", err));
  }, []);

  return (
    <div className="col-span-12">
      {/* CAMBIO AQUÍ: Cambiamos grid-cols-2 por grid-cols-12 para controlar las proporciones */}
      <div className="grid grid-cols-12 gap-4 md:gap-6 mt-4 md:mt-6">
        
        {/* Gráfico 4: Distribución de Ventas (IZQUIERDA - Más grande) */}
        {/* Se le asigna col-span-12 en móviles y lg:col-span-8 en pantallas grandes */}
        <div className="col-span-12 lg:col-span-8 rounded-xl border border-stroke bg-white p-6 shadow-default dark:border-strokedark dark:bg-boxdark min-w-0 overflow-hidden">
          <div className="w-full">
            {catData && (
              <Plot
                data={catData.data}
                layout={{ ...catData.layout, autosize: true }}
                style={{ width: "100%", height: "380px" }}
                config={{ responsive: true, displayModeBar: "hover" }}
              />
            )}
          </div>
        </div>

        {/* Gráfico 5: Participación / Cuota de Mercado (DERECHA - Más pequeña) */}
        {/* Se le asigna col-span-12 en móviles y lg:col-span-4 en pantallas grandes */}
        <div className="col-span-12 lg:col-span-4 rounded-xl border border-stroke bg-white p-6 shadow-default dark:border-strokedark dark:bg-boxdark min-w-0 overflow-hidden">
          <div className="w-full">
            {campData && (
              <Plot
                data={campData.data}
                layout={{ ...campData.layout, autosize: true }}
                style={{ width: "100%", height: "380px" }}
                config={{ responsive: true, displayModeBar: "hover" }}
              />
            )}
          </div>
        </div>

      </div>
    </div>
  );
}