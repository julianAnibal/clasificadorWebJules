"use client";

import dynamic from 'next/dynamic';
import { useEffect, useState, useCallback } from 'react';
import IngestForm from './IngestForm';

const ForceGraph2D = dynamic(() => import('react-force-graph-2d'), { ssr: false });

export default function GraphView() {
  const [data, setData] = useState({ nodes: [], links: [] });
  const [selectedNode, setSelectedNode] = useState<any>(null);

  const fetchGraphData = useCallback(() => {
    fetch('/api/v1/graph/data')
      .then(res => res.json())
      .then(data => setData(data))
      .catch(err => console.error('Error fetching graph:', err));
  }, []);

  useEffect(() => {
    fetchGraphData();
  }, [fetchGraphData]);

  return (
    <div className="flex flex-col h-screen bg-slate-950 text-white">
      <header className="p-4 border-b border-slate-800 bg-slate-900/50 backdrop-blur flex justify-between items-center">
        <h1 className="text-xl font-bold tracking-tight text-blue-400">
          GUIS <span className="text-slate-400 font-normal">| URL Intelligence</span>
        </h1>
        <div className="text-xs text-slate-500 uppercase tracking-widest">
          Knowledge Graph Explorer
        </div>
      </header>

      <div className="flex-1 relative overflow-hidden">
        <IngestForm onIngestSuccess={fetchGraphData} />

        <ForceGraph2D
          graphData={data}
          nodeLabel={(node: any) => node.properties?.title || node.id}
          nodeColor={(node: any) => (node.id === selectedNode?.id ? '#f43f5e' : '#3b82f6')}
          onNodeClick={(node: any) => setSelectedNode(node)}
          linkDirectionalArrowLength={3.5}
          linkDirectionalArrowRelPos={1}
          backgroundColor="#020617"
          linkColor={() => "#334155"}
        />

        {selectedNode && (
          <div className="absolute right-4 top-4 w-80 bg-slate-900/90 p-4 border border-slate-700 rounded shadow-xl backdrop-blur">
            <button
              onClick={() => setSelectedNode(null)}
              className="float-right text-slate-400 hover:text-white"
            >
              ×
            </button>
            <h2 className="text-lg font-bold mb-2 break-words leading-tight">
              {selectedNode.properties?.title || "No title"}
            </h2>
            <div className="text-sm text-slate-500 mb-4 break-all font-mono">
              {selectedNode.id}
            </div>

            <div className="space-y-3 text-sm">
              <div>
                <span className="text-slate-500 uppercase text-[10px] block">Type</span>
                <span className="bg-slate-800 px-2 py-0.5 rounded text-blue-300 capitalize">{selectedNode.properties?.content_type}</span>
              </div>

              {selectedNode.properties?.description && (
                <div>
                  <span className="text-slate-500 uppercase text-[10px] block">Description</span>
                  <p className="text-slate-300 leading-relaxed">{selectedNode.properties.description}</p>
                </div>
              )}

              {selectedNode.properties?.tags?.length > 0 && (
                <div>
                  <span className="text-slate-500 uppercase text-[10px] block">Tags</span>
                  <div className="flex flex-wrap gap-1 mt-1">
                    {selectedNode.properties.tags.map((tag: string) => (
                      <span key={tag} className="bg-blue-900/30 text-blue-400 px-2 py-0.5 rounded-full text-xs border border-blue-800/50">
                        {tag}
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
