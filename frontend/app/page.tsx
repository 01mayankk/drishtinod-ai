"use client";

import { motion } from "framer-motion";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { MoveRight } from "lucide-react";
import { Button } from "@/components/ui/button";

export default function Home() {
  const router = useRouter();
  const [showTagline, setShowTagline] = useState(false);
  const [showContent, setShowContent] = useState(false);

  useEffect(() => {
    const taglineTimer = setTimeout(() => setShowTagline(true), 1500);
    const contentTimer = setTimeout(() => setShowContent(true), 3500);
    return () => {
      clearTimeout(taglineTimer);
      clearTimeout(contentTimer);
    };
  }, []);

  return (
    <main className="min-h-screen flex flex-col items-center justify-center p-8 bg-background overflow-hidden relative">
      <div className="absolute inset-0 flex items-center justify-center pointer-events-none z-0">
        <motion.div
          initial={{ opacity: 0, scale: 0.5 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 2, ease: "easeOut" }}
          className="w-[60vh] h-[60vh] rounded-full bg-indigo-600/10 blur-[100px]"
        />
      </div>

      <div className="z-10 text-center flex flex-col items-center space-y-6">
        <motion.h1
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1.2, delay: 0.5 }}
          className="text-6xl md:text-8xl font-bold tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-indigo-400 via-purple-400 to-indigo-400"
        >
          DrishtiNod AI
        </motion.h1>

        <div className="h-10 flex items-center justify-center">
          {showTagline && (
            <motion.p
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ duration: 1.5 }}
              className="text-xl md:text-2xl text-slate-300 font-light"
            >
              "Understanding the unseen language of expression"
            </motion.p>
          )}
        </div>

        <div className="h-24 pt-8">
          {showContent && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 1 }}
            >
              <Button 
                onClick={() => router.push('/dashboard')}
                className="text-lg rounded-full px-8 py-6 flex items-center gap-3 transition-transform hover:scale-105"
              >
                Enter Dashboard <MoveRight className="w-5 h-5" />
              </Button>
            </motion.div>
          )}
        </div>
      </div>
    </main>
  );
}
