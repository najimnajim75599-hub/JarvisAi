'use client';

import { useState } from 'react';
import { LogOut, Smartphone, Zap, Settings, Activity, ChevronRight } from 'lucide-react';

interface DashboardProps {
  onLogout: () => void;
}

interface Device {
  id: string;
  name: string;
  status: 'online' | 'offline';
  lastSeen: string;
  type: string;
}

export default function Dashboard({ onLogout }: DashboardProps) {
  const [devices] = useState<Device[]>([
    { id: '1', name: 'Primary Phone', status: 'online', lastSeen: 'Just now', type: 'Android' },
    { id: '2', name: 'Tablet Device', status: 'online', lastSeen: '5 mins ago', type: 'Android' },
    { id: '3', name: 'Desktop', status: 'offline', lastSeen: '2 hours ago', type: 'Windows' },
  ]);

  const handleLogout = () => {
    sessionStorage.removeItem('jarvis_admin_auth');
    onLogout();
  };

  return (
    <div className="min-h-screen pb-8">
      {/* Header */}
      <header className="bg-gray-800 border-b border-gray-700 sticky top-0 z-50">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div>
              <h1 className="text-2xl font-bold text-white">Jarvis Dashboard</h1>
              <p className="text-gray-400 text-sm">Admin Control Panel</p>
            </div>
            <button
              onClick={handleLogout}
              className="flex items-center gap-2 bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-lg transition"
            >
              <LogOut className="w-4 h-4" />
              <span className="text-sm font-medium">Logout</span>
            </button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <StatCard
            icon={<Smartphone className="w-6 h-6" />}
            label="Connected Devices"
            value="2"
            subtext="Online"
            color="blue"
          />
          <StatCard
            icon={<Zap className="w-6 h-6" />}
            label="System Status"
            value="Active"
            subtext="All systems operational"
            color="green"
          />
          <StatCard
            icon={<Activity className="w-6 h-6" />}
            label="Last Activity"
            value="Just now"
            subtext="Recent sync"
            color="purple"
          />
        </div>

        {/* Devices Section */}
        <div className="bg-gray-800 rounded-lg border border-gray-700 overflow-hidden">
          <div className="p-6 border-b border-gray-700">
            <h2 className="text-xl font-bold text-white flex items-center gap-2">
              <Smartphone className="w-5 h-5 text-blue-500" />
              Connected Devices
            </h2>
          </div>

          <div className="divide-y divide-gray-700">
            {devices.map((device) => (
              <DeviceItem key={device.id} device={device} />
            ))}
          </div>
        </div>

        {/* Quick Actions */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-8">
          <ActionCard
            icon={<Settings className="w-5 h-5" />}
            title="Device Settings"
            description="Configure connected devices and preferences"
          />
          <ActionCard
            icon={<Activity className="w-5 h-5" />}
            title="View Logs"
            description="Check system activity and device logs"
          />
        </div>

        {/* Footer */}
        <div className="mt-12 text-center text-gray-400 text-sm">
          <p>Jarvis Admin Dashboard v1.0 • Secure Access</p>
        </div>
      </div>
    </div>
  );
}

interface StatCardProps {
  icon: React.ReactNode;
  label: string;
  value: string | number;
  subtext: string;
  color: 'blue' | 'green' | 'purple';
}

function StatCard({ icon, label, value, subtext, color }: StatCardProps) {
  const colorClasses = {
    blue: 'bg-blue-500/10 border-blue-500/30 text-blue-400',
    green: 'bg-green-500/10 border-green-500/30 text-green-400',
    purple: 'bg-purple-500/10 border-purple-500/30 text-purple-400',
  };

  return (
    <div className={`bg-gray-800 border rounded-lg p-6 ${colorClasses[color]}`}>
      <div className="flex items-start justify-between">
        <div>
          <p className="text-gray-400 text-sm mb-2">{label}</p>
          <p className="text-3xl font-bold text-white mb-1">{value}</p>
          <p className="text-sm text-gray-400">{subtext}</p>
        </div>
        <div className="text-2xl">{icon}</div>
      </div>
    </div>
  );
}

interface DeviceItemProps {
  device: Device;
}

function DeviceItem({ device }: DeviceItemProps) {
  return (
    <div className="p-6 hover:bg-gray-700/50 transition cursor-pointer">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <div className="w-12 h-12 bg-gray-700 rounded-lg flex items-center justify-center">
            <Smartphone className="w-6 h-6 text-gray-400" />
          </div>
          <div>
            <h3 className="text-white font-medium">{device.name}</h3>
            <p className="text-gray-400 text-sm">{device.type} • {device.lastSeen}</p>
          </div>
        </div>
        <div className="flex items-center gap-3">
          <span
            className={`inline-block w-2 h-2 rounded-full ${
              device.status === 'online' ? 'bg-green-500' : 'bg-gray-500'
            }`}
          />
          <span className={device.status === 'online' ? 'text-green-400' : 'text-gray-400'}>
            {device.status === 'online' ? 'Online' : 'Offline'}
          </span>
          <ChevronRight className="w-5 h-5 text-gray-400" />
        </div>
      </div>
    </div>
  );
}

interface ActionCardProps {
  icon: React.ReactNode;
  title: string;
  description: string;
}

function ActionCard({ icon, title, description }: ActionCardProps) {
  return (
    <div className="bg-gray-800 border border-gray-700 rounded-lg p-6 hover:border-blue-500/50 hover:bg-gray-700/50 transition cursor-pointer">
      <div className="flex items-start gap-4">
        <div className="text-blue-500 mt-1">{icon}</div>
        <div>
          <h3 className="text-white font-medium mb-1">{title}</h3>
          <p className="text-gray-400 text-sm">{description}</p>
        </div>
      </div>
    </div>
  );
}
