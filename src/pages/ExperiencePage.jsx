import React from 'react';
import Experience from '../components/Experience';
import LinuxVmSection from '../components/LinuxVmSection';

export default function ExperiencePage() {
  return (
    <div className="pt-24 pb-12 space-y-12">
      <Experience />
      <LinuxVmSection />
    </div>
  );
}
