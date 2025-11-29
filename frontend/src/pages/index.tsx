import React, { useState } from 'react';
import dynamic from 'next/dynamic';
import axios from 'axios';

const ForceGraph2D = dynamic(() => import('react-force-graph-2d'), { ssr: false });

export default function Home() {
  const [keyword, setKeyword] = useState('');
  const [report, setReport] = useState(null);
  const [graphData, setGraphData] = useState({ nodes: [], links: [] });
  const [loading, setLoading] = useState(false);

  const scan = async () => {
    setLoading(true);
    const res = await axios.post('http://localhost:8000/api/scan', { keyword });
    setReport(res.data.report);
    
    const graphRes = await axios.get('http://localhost:8000/api/graph');
    setGraphData(graphRes.data);
    setLoading(false);
  };

  return (
    <div style={{ background: '#0f172a', color: 'white', minHeight: '100vh', padding: '2rem' }}>
      <h1>Veracity Agentic Platform</h1>
      <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
        <input 
          value={keyword} 
          onChange={e => setKeyword(e.target.value)}
          placeholder="Enter Keyword..." 
          style={{ padding: '10px', color: 'black' }}
        />
        <button onClick={scan} style={{ padding: '10px', background: 'blue', color: 'white' }}>
            {loading ? 'Agents Scanning...' : 'Deploy Swarm'}
        </button>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
        <div style={{ background: '#1e293b', padding: '20px', borderRadius: '10px' }}>
           <h2>Agent Analysis</h2>
           <pre style={{ whiteSpace: 'pre-wrap' }}>{report || "No Data"}</pre>
        </div>
        <div style={{ background: '#1e293b', padding: '20px', borderRadius: '10px', height: '500px' }}>
           <h2>CIB Network</h2>
           {typeof window !== 'undefined' && (
             <ForceGraph2D 
                graphData={graphData} 
                nodeAutoColorBy="id"
                backgroundColor="#1e293b"
             />
           )}
        </div>
      </div>
    </div>
  );
}