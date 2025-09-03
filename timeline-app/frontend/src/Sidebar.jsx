import React from "react";

export function Sidebar({ templates }) {
  const onDragStart = (tmpl) => (e) => {
    e.dataTransfer.setData("application/x-template", JSON.stringify(tmpl));
    e.dataTransfer.effectAllowed = "copy";
  };

  const categories = Array.from(new Set(templates.map(t => t.category || "Other")));

  return (
    <aside className="w-64 border-r bg-white flex flex-col">
      <div className="p-3 border-b">
        <div className="font-semibold">Templates</div>
        <div className="text-xs text-gray-500">Drag onto timeline</div>
      </div>
      <div className="flex-1 overflow-auto p-2 space-y-4">
        {categories.map(cat => (
          <div key={cat}>
            <div className="px-2 py-1 text-xs uppercase text-gray-500 tracking-wide">{cat}</div>
            <div className="space-y-2">
              {templates.filter(t => (t.category || "Other") === cat).map(tmpl => (
                <div
                  key={tmpl.id}
                  draggable
                  onDragStart={onDragStart(tmpl)}
                  className="px-3 py-2 rounded-lg border cursor-grab active:cursor-grabbing"
                  style={{ background: tmpl.color }}
                  title={`Default ${tmpl.default_duration_days} day(s)`}
                >
                  <div className="text-sm font-medium">{tmpl.title}</div>
                  <div className="text-xs opacity-70">~{tmpl.default_duration_days} day(s)</div>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </aside>
  );
}
