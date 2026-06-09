import EcommerceMetrics from "../../components/ecommerce/EcommerceMetrics";
import MonthlySalesChart from "../../components/ecommerce/MonthlySalesChart";
import StatisticsChart from "../../components/ecommerce/StatisticsChart";
import MonthlyTarget from "../../components/ecommerce/MonthlyTarget";
import PageMeta from "../../components/common/PageMeta";
import ExtraCharts from "../../components/ecommerce/ExtraCharts";

export default function Home() {
  return (
    <>
      <PageMeta
        title="Retail Analytics Dashboard | Prueba Técnica"
        description="Panel de control avanzado para el análisis de rendimiento de ventas, inversión publicitaria y eficiencia de ROAS."
      />
      
      <div className="grid grid-cols-12 gap-4 md:gap-6">
        {/* Bloque Izquierdo: KPIs y Tendencia Mensual */}
        <div className="col-span-12 space-y-6 xl:col-span-7">
          {/* Tarjetas Superiores: Sales, Spend, etc. */}
          <EcommerceMetrics />

          {/* Gráfica de Tendencia Temporal (Ventas MoM) */}
          <MonthlySalesChart />
        </div>

        {/* Bloque Derecho: ROAS Global / Cuota de Retailers */}
        <div className="col-span-12 xl:col-span-5">
          <MonthlyTarget />
        </div>

        {/* Bloque Inferior Completo: Análisis Avanzado de Eficiencia */}
        {/* Aquí es donde incrustaremos tu Scatter Plot interactivo de Plotly */}
        <div className="col-span-12">
          <StatisticsChart />
        </div>

        <ExtraCharts />
      </div>
    </>
  );
}