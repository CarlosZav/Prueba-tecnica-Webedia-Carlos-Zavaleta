import { useEffect, useState } from "react";
import Plot from "react-plotly.js";

export default function StatisticsChart() {
  const [chartData, setChartData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // React busca directamente en la carpeta 'public' de forma automática
    fetch("/data/scatter_chart.json")
      .then((response) => response.json())
      .then((data) => {
        setChartData(data);
        setLoading(false);
      })
      .catch((error) => console.error("Error cargando el Scatter Plot:", error));
  }, []);

  if (loading) {
    return <div className="p-6 text-center bg-white rounded-xl border dark:bg-gray-900">Cargando Analítica Avanzada...</div>;
  }

  return (
    <div className="rounded-xl border border-stroke bg-white p-6 shadow-default dark:border-strokedark dark:bg-boxdark">

      <div className="w-full overflow-hidden">
        {chartData && (
          <Plot
            data={chartData.data}
            layout={{
              ...chartData.layout,
              autosize: true, // Hace que la gráfica se adapte al tamaño de la pantalla
              useResizeHandler: true,
            }}
            style={{ width: "100%", height: "500px" }}
            config={{ responsive: true, displayModeBar: true }}
          />
        )}
      </div>
    </div>
  );
}