import { useEffect, useState } from "react";
// @ts-ignore
import Plot from "react-plotly.js";

export default function MonthlySalesChart() {
  const [chartData, setChartData] = useState<any>(null);

  useEffect(() => {
    fetch("/data/categorias_chart.json")
      .then((res) => res.json())
      .then((data) => setChartData(data));
  }, []);

  return (
    <div className="rounded-xl border border-gray-200 bg-white p-6 shadow-sm dark:border-gray-800 dark:bg-gray-900">
      <div className="w-full overflow-hidden">
        {chartData && (
          <Plot
            data={chartData.data}
            layout={{ ...chartData.layout, autosize: true }}
            style={{ width: "100%", height: "400px" }}
            config={{ responsive: true, displayModeBar: "hover" }}
          />
        )}
      </div>
    </div>
  );
}