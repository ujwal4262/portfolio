import React from 'react';
import { motion } from 'framer-motion';
import { Terminal, Layers, Network, CheckCircle2 } from 'lucide-react';
import { portfolioData } from '../data/portfolioData';

export default function LinuxVmSection() {
  const { badge, title, subtitle, items } = portfolioData.dailyLinuxVm;

  const iconMap = {
    Terminal: <Terminal size={20} className="text-emerald-400" />,
    Layers: <Layers size={20} className="text-indigo-400" />,
    Network: <Network size={20} className="text-purple-400" />
  };

  return (
    <section id="linux-vm" className="py-20 relative bg-slate-950/40 border-t border-b border-slate-900">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">

        {/* Header */}
        <div className="text-center max-w-3xl mx-auto mb-14 space-y-3">
          <div className="inline-flex items-center space-x-2 text-xs font-mono tracking-widest text-emerald-400 uppercase">
            <span>{badge}</span>
          </div>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-slate-100 tracking-tight">
            {title}
          </h2>
          <p className="text-slate-400 text-sm sm:text-base">
            {subtitle}
          </p>
          <div className="w-12 h-1 bg-gradient-to-r from-emerald-500 to-indigo-500 mx-auto rounded-full" />
        </div>

        {/* Cards Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {items.map((item, idx) => (
            <motion.div
              key={item.id}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.4, delay: idx * 0.1 }}
              className="glass-panel p-6 rounded-2xl border border-slate-800/80 hover:border-emerald-500/40 transition-all duration-300 flex flex-col justify-between group"
            >
              <div>
                <div className="flex items-center justify-between gap-2 mb-4">
                  <div className="p-2.5 rounded-xl bg-slate-900 border border-slate-800 group-hover:bg-emerald-500/10 transition-colors">
                    {iconMap[item.icon]}
                  </div>
                  <span className="text-[11px] font-mono px-2.5 py-1 rounded-md bg-emerald-500/10 border border-emerald-500/20 text-emerald-400">
                    {item.tag}
                  </span>
                </div>

                <h3 className="text-lg font-bold text-slate-100 tracking-tight mb-2">
                  {item.title}
                </h3>
                <p className="text-xs sm:text-sm text-slate-400 leading-relaxed mb-4">
                  {item.description}
                </p>

                <div className="pt-4 border-t border-slate-800/80 space-y-2.5">
                  {item.points.map((pt, i) => (
                    <div key={i} className="flex items-start space-x-2 text-xs text-slate-300">
                      <CheckCircle2 size={14} className="text-emerald-400 shrink-0 mt-0.5" />
                      <span>{pt}</span>
                    </div>
                  ))}
                </div>
              </div>
            </motion.div>
          ))}
        </div>

      </div>
    </section>
  );
}
