import { useEffect, useState } from "react";

export default function EcommerceMetrics() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    fetch("/data/kpis.json")
      .then((res) => res.json())
      .then((json) => setData(json))
      .catch((err) => console.error("Error al cargar KPIs:", err));
  }, []);

  if (!data) {
    return <div className="p-4 text-black dark:text-white font-medium">Cargando métricas del Retail...</div>;
  }

  return (
  <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4 md:gap-6">
    
    {/* 1. VENTAS TOTALES */}
    <div className="rounded-xl border border-stroke bg-white py-4 px-6 shadow-default dark:border-strokedark dark:bg-boxdark">
      <div className="flex h-9 w-9 items-center justify-center rounded-full bg-meta-2 dark:bg-meta-4">
        <span className="text-base">💰</span>
      </div>
      <div className="mt-3 flex items-end justify-between">
        <div>
          <h4 className="text-xl font-bold text-black dark:text-white">
            ${data.total_sales.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </h4>
          <span className="text-xs font-medium text-gray-500 dark:text-gray-400">Ventas Totales</span>
        </div>
      </div>
    </div>

    {/* 2. INVERSIÓN PUBLICITARIA */}
    <div className="rounded-xl border border-stroke bg-white py-4 px-6 shadow-default dark:border-strokedark dark:bg-boxdark">
      <div className="flex h-9 w-9 items-center justify-center rounded-full bg-meta-2 dark:bg-meta-4">
        <span className="text-base">📊</span>
      </div>
      <div className="mt-3 flex items-end justify-between">
        <div>
          <h4 className="text-xl font-bold text-black dark:text-white">
            ${data.total_spend.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </h4>
          <span className="text-xs font-medium text-gray-500 dark:text-gray-400">Inversión (Spend)</span>
        </div>
      </div>
    </div>

    {/* 3. ROAS PROMEDIO */}
    <div className="rounded-xl border border-stroke bg-white py-4 px-6 shadow-default dark:border-strokedark dark:bg-boxdark">
      <div className="flex h-9 w-9 items-center justify-center rounded-full bg-meta-2 dark:bg-meta-4">
        <span className="text-base">🚀</span>
      </div>
      <div className="mt-3 flex items-end justify-between">
        <div>
          <h4 className="text-xl font-bold text-black dark:text-white">
            {data.roas_promedio.toFixed(2)}x
          </h4>
          <span className="text-xs font-medium text-gray-500 dark:text-gray-400">ROAS Promedio</span>
        </div>
      </div>
    </div>

    {/* 4. CTR GLOBAL */}
    <div className="rounded-xl border border-stroke bg-white py-4 px-6 shadow-default dark:border-strokedark dark:bg-boxdark">
      <div className="flex h-9 w-9 items-center justify-center rounded-full bg-meta-2 dark:bg-meta-4">
        <span className="text-base">🎯</span>
      </div>
      <div className="mt-3 flex items-end justify-between">
        <div>
          <h4 className="text-xl font-bold text-black dark:text-white">
            {data.ctr_global.toFixed(2)}%
          </h4>
          <span className="text-xs font-medium text-gray-500 dark:text-gray-400">CTR Global</span>
        </div>
      </div>
    </div>

  </div>
);
}