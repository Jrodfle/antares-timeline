import React, { useEffect, useMemo, useRef, useState } from "react";
import Timeline, { TimelineMarkers, TodayMarker } from "react-calendar-timeline";
import "react-calendar-timeline/lib/Timeline.css";
import dayjs from "dayjs";
import { api } from "./api.js";
import { Sidebar } from "./Sidebar.jsx";

function ms(d) { return d.valueOf(); }

export default function App() {
  const [groups, setGroups] = useState([]);
  const [items, setItems] = useState([]);
  const [templates, setTemplates] = useState([]);
  const [visible, setVisible] = useState({
    start: dayjs().startOf("week").subtract(1, "week"),
    end: dayjs().endOf("week").add(3, "week"),
  });

  const rowHeight = 44;
  const headerLabelHeight = 28;
  const headerLabelGroupHeight = 32;

  const fetchAll = async () => {
    const [g, i, t] = await Promise.all([
      api.get("/api/groups"),
      api.get("/api/items"),
      api.get("/api/templates"),
    ]);
    setGroups(g.data.map(g => ({ id: g.id, title: g.name })));

    setItems(i.data.map(x => ({
      id: x.id,
      group: x.group_id,
      title: x.title,
      start_time: x.start_ts,
      end_time: x.end_ts,
      canMove: true,
      canResize: "both",
      itemProps: {
        style: { background: x.color || "#999", color: "#222" },
        "data-category": x.category || "",
      },
    })));

    setTemplates(t.data);
  };

  useEffect(() => { fetchAll(); }, []);

  const onItemMove = async (itemId, dragTime, newGroupOrder) => {
    try {
      const newGroup = groups[newGroupOrder];
      const theItem = items.find(i => i.id === itemId);
      const duration = theItem.end_time - theItem.start_time;
      const payload = { start_ts: dragTime, end_ts: dragTime + duration, group_id: newGroup.id };
      await api.put(`/api/items/${itemId}`, payload);
      await fetchAll();
    } catch (e) {
      console.error(e);
      alert("Failed to move item");
    }
  };

  const onItemResize = async (itemId, time, edge) => {
    try {
      const theItem = items.find(i => i.id === itemId);
      const payload = edge === "left" ? { start_ts: time } : { end_ts: time };
      await api.put(`/api/items/${itemId}`, payload);
      await fetchAll();
    } catch (e) {
      console.error(e);
      alert("Failed to resize item");
    }
  };

  // Drop new template on timeline
  const containerRef = useRef(null);

  const handleDragOver = (e) => {
    if (e.dataTransfer.types?.includes("application/x-template")) {
      e.preventDefault();
    }
  };

  const handleDrop = async (e) => {
    const data = e.dataTransfer.getData("application/x-template");
    if (!data) return;
    const tmpl = JSON.parse(data);
    const rect = containerRef.current.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    const headerH = headerLabelHeight + headerLabelGroupHeight;
    const groupIndex = Math.floor((y - headerH) / rowHeight);
    if (groupIndex < 0 || groupIndex >= groups.length) return;

    const timeRange = ms(visible.end) - ms(visible.start);
    const t = ms(visible.start) + Math.round((x / rect.width) * timeRange);
    const start = dayjs(t).startOf("day");
    const end = start.add(tmpl.default_duration_days, "day");

    try {
      await api.post("/api/items", {
        template_id: tmpl.id,
        group_id: groups[groupIndex].id,
        start_ts: ms(start),
      });
      await fetchAll();
    } catch (err) {
      console.error(err);
      alert("Failed to create item");
    }
  };

  const defaultTimeStart = useMemo(() => ms(visible.start), [visible.start]);
  const defaultTimeEnd = useMemo(() => ms(visible.end), [visible.end]);

  return (
    <div className="h-screen flex flex-col">
      <header className="p-3 bg-white border-b flex items-center justify-between">
        <div className="font-semibold">Antares Timeline</div>
        <div className="text-sm text-gray-500">Drag templates → onto timeline. Drag/resize blocks to adjust.</div>
      </header>
      <div className="flex flex-1 min-h-0">
        <Sidebar templates={templates} />
        <div className="flex-1 relative" onDragOver={handleDragOver} onDrop={handleDrop} ref={containerRef}>
          <Timeline
            groups={groups}
            items={items}
            lineHeight={rowHeight}
            itemHeightRatio={0.75}
            defaultTimeStart={defaultTimeStart}
            defaultTimeEnd={defaultTimeEnd}
            canMove={true}
            canResize={"both"}
            stackItems={true}
            onItemMove={onItemMove}
            onItemResize={onItemResize}
            headerLabelGroupHeight={headerLabelGroupHeight}
            headerLabelHeight={headerLabelHeight}
            onTimeChange={(start, end) => setVisible({ start: dayjs(start), end: dayjs(end) })}
          >
            <TimelineMarkers>
              <TodayMarker />
            </TimelineMarkers>
          </Timeline>
        </div>
      </div>
    </div>
  );
}
