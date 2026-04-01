"use client";

import { useState } from 'react';
import { Plus, Search, Loader2 } from 'lucide-react';

export default function IngestForm({ onIngestSuccess }: { onIngestSuccess: () => void }) {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await fetch('/api/v1/ingest', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url, tags: [] }),
      });
      if (res.ok) {
        setUrl('');
        onIngestSuccess();
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="absolute left-4 top-4 z-10 w-96 space-y-2">
      <form onSubmit={handleSubmit} className="flex gap-2 bg-slate-900/90 p-2 border border-slate-700 rounded shadow-xl backdrop-blur">
        <input
          type="url"
          placeholder="Enter URL to index..."
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          required
          className="flex-1 bg-transparent border-none focus:ring-0 text-sm text-white placeholder-slate-500"
        />
        <button
          type="submit"
          disabled={loading}
          className="bg-blue-600 hover:bg-blue-500 p-2 rounded disabled:opacity-50"
        >
          {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Plus className="w-4 h-4" />}
        </button>
      </form>

      <div className="flex gap-2 bg-slate-900/90 p-2 border border-slate-700 rounded shadow-xl backdrop-blur">
        <Search className="w-4 h-4 text-slate-500 ml-2 mt-2" />
        <input
          type="text"
          placeholder="Semantic search..."
          className="flex-1 bg-transparent border-none focus:ring-0 text-sm text-white placeholder-slate-500"
        />
      </div>
    </div>
  );
}
