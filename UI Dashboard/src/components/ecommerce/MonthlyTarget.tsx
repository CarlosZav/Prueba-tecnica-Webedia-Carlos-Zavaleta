import { useEffect, useState } from "react";
// @ts-ignore
import Plot from "react-plotly.js";

export default function MonthlySalesChart() {
  const [chartData, setChartData] = useState<any>(null);

  useEffect(() => {
    fetch("/data/tendencia_chart.json")
      .then(res => res.json())
      .then(data => setChartData(data));
  }, []);

  return (
    <div className="rounded-xl border border-stroke bg-white p-6 shadow-default dark:border-strokedark dark:bg-boxdark">
      {chartData && (
        <Plot
          data={chartData.data}
          layout={{ ...chartData.layout, autosize: true }}
          style={{ width: "100%", height: "550px" }}
          config={{ responsive: true }}
        />
      )}
    </div>
  );
}