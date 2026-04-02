"use client";

import { useState, useEffect, useRef } from "react";
import { motion } from "framer-motion";
import { Camera, Settings, Activity, FileText } from "lucide-react";
import { Button } from "@/components/ui/button";

export default function Dashboard() {
  const [isCameraActive, setIsCameraActive] = useState(false);
  const [logs, setLogs] = useState<string[]>([]);
  const videoRef = useRef<HTMLVideoElement>(null);
  const [currentModText, setCurrentModText] = useState("GO (affirmed)");

  const startCamera = async () => {
    setIsCameraActive(true);
    addLog("Initializing camera feed...");
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ video: true });
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
      }
      addLog("Camera connected successfully.");
    } catch (err) {
      addLog("Error accessing camera.");
    }
  };

  const addLog = (msg: string) => {
    setLogs((prev) => [...prev, `[${new Date().toLocaleTimeString()}] ${msg}`]);
  };

  useEffect(() => {
    addLog("System ready. Pending video input.");
  }, []);

  return (
    <div className="min-h-screen p-6 flex flex-col space-y-6">
      <header className="flex justify-between items-center px-4 py-4 glass rounded-2xl z-10 relative">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-full bg-indigo-600 flex items-center justify-center shadow-lg shadow-indigo-600/40">
            <Activity className="text-white w-5 h-5" />
          </div>
          <h1 className="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-white to-slate-400">
            DrishtiNod Dashboard
          </h1>
        </div>
        <div className="flex items-center gap-4">
          <span className="flex h-3 w-3">
            <span className="animate-ping absolute inline-flex h-3 w-3 rounded-full bg-emerald-400 opacity-75"></span>
            <span className="relative inline-flex rounded-full h-3 w-3 bg-emerald-500"></span>
          </span>
          <span className="text-sm text-slate-300">API Connected</span>
          <Button variant="ghost" size="icon" className="text-slate-300 hover:text-white rounded-full">
            <Settings className="w-5 h-5" />
          </Button>
        </div>
      </header>

      <main className="flex-1 grid grid-cols-1 lg:grid-cols-3 gap-6 z-10 relative">
        {/* Left Column: Camera Feed */}
        <div className="lg:col-span-2 flex flex-col space-y-4">
          <div className="glass-glow rounded-3xl p-1 relative overflow-hidden h-[600px] flex items-center justify-center bg-black/40">
            {!isCameraActive ? (
              <div className="flex flex-col items-center space-y-4">
                <Camera className="w-16 h-16 text-slate-500" />
                <Button onClick={startCamera}>Start Camera Feed</Button>
              </div>
            ) : (
              <video
                ref={videoRef}
                autoPlay
                playsInline
                muted
                className="w-full h-full object-cover rounded-3xl mirror"
                style={{ transform: "scaleX(-1)" }}
              />
            )}
            
            {/* Overlay Elements */}
            <div className="absolute top-6 left-6 flex space-x-2">
               <div className="px-3 py-1 rounded-full bg-black/50 backdrop-blur-md text-xs font-semibold uppercase tracking-widest text-indigo-300 border border-indigo-500/30">
                 LIVE
               </div>
            </div>
          </div>
        </div>

        {/* Right Column: Inferences and Chat UI */}
        <div className="flex flex-col space-y-6">
           <div className="glass flex-1 rounded-3xl p-6 flex flex-col">
             <div className="flex items-center gap-3 mb-6">
               <FileText className="text-indigo-400 w-5 h-5" />
               <h2 className="text-lg font-semibold text-slate-200">Text Modifier Engine</h2>
             </div>
             
             <div className="flex-1 flex flex-col space-y-4">
               {/* Base Sign */}
               <div className="bg-slate-900/50 rounded-xl p-4 border border-white/5">
                 <p className="text-xs text-slate-400 mb-1">Detected Base Sign</p>
                 <p className="font-mono text-xl text-slate-200">"GO"</p>
               </div>
               
               {/* Head Movement */}
               <div className="bg-slate-900/50 rounded-xl p-4 border border-white/5">
                 <p className="text-xs text-slate-400 mb-1">Head Feature</p>
                 <motion.p 
                   key={currentModText}
                   initial={{ opacity: 0, x: -10 }}
                   animate={{ opacity: 1, x: 0 }}
                   className="font-mono text-xl text-indigo-400"
                 >
                   NOD (Positive)
                 </motion.p>
               </div>

               {/* Final Translation Output */}
               <div className="mt-auto bg-gradient-to-br from-indigo-900/40 to-purple-900/40 rounded-xl p-6 border border-indigo-500/20 shadow-inner">
                 <p className="text-xs text-indigo-300 mb-2 uppercase tracking-widest font-semibold">Final Output</p>
                 <h3 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-white to-slate-300">
                   {currentModText}
                 </h3>
               </div>
             </div>
           </div>

           {/* System Logs */}
           <div className="glass h-48 rounded-3xl p-4 flex flex-col">
             <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2 px-2">System Events</h3>
             <div className="flex-1 overflow-y-auto space-y-1 font-mono text-[10px] text-slate-500 px-2 scrollbar-thin">
               {logs.map((log, i) => (
                 <p key={i} className="leading-tight">{log}</p>
               ))}
             </div>
           </div>
        </div>
      </main>
    </div>
  );
}
