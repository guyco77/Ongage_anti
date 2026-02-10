import os

file_path = 'landing_page.html'
with open(file_path, 'r') as f:
    lines = f.readlines()

# Indetify start and end
start_marker_line = -1
end_marker_line = -1

for i, line in enumerate(lines):
    if '<!-- Section 2: Features Bento Grid -->' in line:
        start_marker_line = i
    if '<!-- Section 3: Use Case Focus -->' in line:
        end_marker_line = i

if start_marker_line == -1 or end_marker_line == -1:
    print("Could not find markers")
    print(f"Start: {start_marker_line}, End: {end_marker_line}")
    exit(1)

# New content - adding id="features" to the section tag
new_content = """    <!-- Features Bento Grid -->
    <section id="features" class="py-24 px-6 bg-surface/30 border-t border-border">
        <div class="max-w-[1100px] mx-auto">
            <div class="mb-16">
                <h2 class="text-3xl font-semibold tracking-tight text-primary mb-4">Everything you need to send<br>with confidence.</h2>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                
                <!-- Feature 1: Template Engine -->
                <div class="col-span-1 md:col-span-2 group border border-border rounded-xl bg-white hover:shadow-card transition-all duration-300 relative overflow-hidden flex flex-col md:flex-row h-full">
                    <div class="p-8 flex flex-col justify-center md:w-1/2 relative z-10">
                        <div class="w-10 h-10 bg-surface border border-border rounded-[8px] flex items-center justify-center mb-6 text-primary">
                            <iconify-icon icon="solar:pen-new-square-linear" width="20"></iconify-icon>
                        </div>
                        <h3 class="text-lg font-semibold text-primary mb-2">Visual Template Builder</h3>
                        <p class="text-sm text-secondary leading-relaxed">
                            Drag, drop, and customize logic. Our hybrid editor lets developers write code while marketers tweak copy, all in one synchronized workspace.
                        </p>
                    </div>
                    <div class="md:w-1/2 bg-surface/50 border-l border-border relative flex items-center justify-center p-6 overflow-hidden">
                        <!-- UI Mockup: Email Builder -->
                        <div class="bg-white border border-border rounded-lg shadow-sm w-full max-w-[320px] h-[220px] flex overflow-hidden transform group-hover:scale-105 transition-transform duration-500">
                            <!-- Sidebar -->
                            <div class="w-12 border-r border-border bg-gray-50 flex flex-col items-center py-3 gap-3">
                                <div class="w-6 h-6 rounded bg-white border border-border shadow-sm"></div>
                                <div class="w-6 h-6 rounded bg-white border border-border shadow-sm"></div>
                                <div class="w-6 h-6 rounded bg-white border border-border shadow-sm"></div>
                                <div class="mt-auto w-6 h-6 rounded-full bg-gray-200"></div>
                            </div>
                            <!-- Canvas -->
                            <div class="flex-1 p-4 bg-white relative">
                                <div class="absolute top-2 right-2 flex gap-1">
                                    <div class="w-2 h-2 rounded-full bg-red-400"></div>
                                    <div class="w-2 h-2 rounded-full bg-yellow-400"></div>
                                </div>
                                <div class="border border-dashed border-gray-200 rounded p-2 h-full flex flex-col gap-2">
                                    <div class="h-20 bg-gray-100 rounded w-full flex items-center justify-center text-[10px] text-gray-400">Header Image</div>
                                    <div class="space-y-1.5 p-1">
                                        <div class="h-2 bg-gray-100 rounded w-3/4"></div>
                                        <div class="h-2 bg-gray-100 rounded w-full"></div>
                                        <div class="h-2 bg-gray-100 rounded w-5/6"></div>
                                    </div>
                                    <div class="h-6 w-24 bg-primary text-white text-[8px] flex items-center justify-center rounded self-start mt-2">View Order</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Feature 2: Logs -->
                <div class="col-span-1 group border border-border rounded-xl bg-white hover:shadow-card transition-all duration-300 relative overflow-hidden h-[400px]">
                    <div class="p-8 h-full flex flex-col relative z-10">
                        <div class="w-10 h-10 bg-surface border border-border rounded-[8px] flex items-center justify-center mb-6 text-primary">
                            <iconify-icon icon="solar:history-linear" width="20"></iconify-icon>
                        </div>
                        <h3 class="text-lg font-semibold text-primary mb-2">90-Day Retention</h3>
                        <p class="text-sm text-secondary leading-relaxed mb-6">
                            Trace every event. Search millions of logs in milliseconds to debug delivery issues.
                        </p>
                        
                        <!-- Log UI -->
                        <div class="mt-auto -mx-8 -mb-8 border-t border-border">
                            <div class="bg-surface/30 p-4 space-y-2">
                                <div class="flex items-center justify-between text-[10px] bg-white border border-border p-2 rounded shadow-sm hover:border-red-200 transition-colors cursor-default">
                                    <div class="flex items-center gap-2">
                                        <div class="w-1.5 h-1.5 rounded-full bg-red-500 shadow-[0_0_8px_rgba(239,68,68,0.5)]"></div>
                                        <span class="font-mono text-primary font-medium">bounce</span>
                                    </div>
                                    <span class="text-secondary">2m ago</span>
                                </div>
                                <div class="flex items-center justify-between text-[10px] bg-white border border-border p-2 rounded shadow-sm opacity-60">
                                    <div class="flex items-center gap-2">
                                        <div class="w-1.5 h-1.5 rounded-full bg-green-500"></div>
                                        <span class="font-mono text-secondary">delivered</span>
                                    </div>
                                    <span class="text-secondary">4m ago</span>
                                </div>
                                <div class="flex items-center justify-between text-[10px] bg-white border border-border p-2 rounded shadow-sm opacity-40">
                                    <div class="flex items-center gap-2">
                                        <div class="w-1.5 h-1.5 rounded-full bg-blue-500"></div>
                                        <span class="font-mono text-secondary">open</span>
                                    </div>
                                    <span class="text-secondary">5m ago</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Feature 3: Smart Routing -->
                <div class="col-span-1 group border border-border rounded-xl bg-white hover:shadow-card transition-all duration-300 relative overflow-hidden">
                    <div class="p-8 h-full flex flex-col">
                        <div class="w-10 h-10 bg-surface border border-border rounded-[8px] flex items-center justify-center mb-6 text-primary">
                            <iconify-icon icon="solar:route-linear" width="20"></iconify-icon>
                        </div>
                        <h3 class="text-lg font-semibold text-primary mb-2">Intelligent Routing</h3>
                        <p class="text-sm text-secondary leading-relaxed mb-8">
                            Automatically switch between SendGrid, SES, and Mailgun based on performance.
                        </p>

                        <!-- Routing Diagram -->
                        <div class="relative flex-1 min-h-[140px] flex flex-col items-center justify-center">
                            <!-- Connection Lines -->
                            <div class="absolute inset-0 flex justify-center">
                                <div class="w-[1px] h-full bg-gradient-to-b from-border via-border to-transparent"></div>
                                <div class="absolute top-1/2 w-32 h-[1px] bg-border"></div>
                                <div class="absolute top-1/2 -left-4 h-12 w-[1px] bg-border mt-0 origin-top rotate-0"></div> <!-- Left vertical stub -->
                                <div class="absolute top-1/2 left-4 h-12 w-[1px] bg-border mt-0 origin-top rotate-0"></div> <!-- Right vertical stub -->
                            </div>
                            
                            <!-- Middle Logic -->
                            <div class="z-10 bg-white border border-border text-[10px] px-3 py-1.5 rounded-full shadow-sm flex items-center gap-1 mb-6 animate-pulse-slow">
                                <iconify-icon icon="solar:settings-linear" width="12"></iconify-icon>
                                Optimization Engine
                            </div>

                            <!-- Bottom Nodes -->
                            <div class="flex gap-4 z-10 w-full justify-between px-2 mt-auto">
                                <div class="flex flex-col items-center gap-1">
                                    <div class="w-8 h-8 rounded bg-white border border-border flex items-center justify-center shadow-sm text-xs group-hover:border-green-400 group-hover:text-green-600 transition-colors">
                                        <iconify-icon icon="solar:server-linear" width="14"></iconify-icon>
                                    </div>
                                    <span class="text-[8px] text-secondary font-mono">AWS</span>
                                </div>
                                <div class="flex flex-col items-center gap-1">
                                    <div class="w-8 h-8 rounded bg-white border border-border flex items-center justify-center shadow-sm text-xs opacity-50">
                                        <iconify-icon icon="solar:server-linear" width="14"></iconify-icon>
                                    </div>
                                    <span class="text-[8px] text-secondary font-mono">GCP</span>
                                </div>
                                <div class="flex flex-col items-center gap-1">
                                    <div class="w-8 h-8 rounded bg-white border border-border flex items-center justify-center shadow-sm text-xs opacity-50">
                                        <iconify-icon icon="solar:server-linear" width="14"></iconify-icon>
                                    </div>
                                    <span class="text-[8px] text-secondary font-mono">MG</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Feature 4: A/B Testing (Updated) -->
                <div class="col-span-1 md:col-span-2 group border border-border rounded-xl bg-white hover:shadow-card transition-all duration-300 relative overflow-hidden flex flex-col md:flex-row-reverse h-full">
                    <div class="p-8 flex flex-col justify-center md:w-1/2 relative z-10">
                        <div class="w-10 h-10 bg-surface border border-border rounded-[8px] flex items-center justify-center mb-6 text-primary">
                            <iconify-icon icon="solar:tuning-square-2-linear" width="20"></iconify-icon>
                        </div>
                        <h3 class="text-lg font-semibold text-primary mb-2">Multivariate Experiments</h3>
                        <p class="text-sm text-secondary leading-relaxed">
                            Test subject lines, send times, and content variations. We handle the statistical significance and winner selection.
                        </p>
                    </div>
                    
                    <!-- Visual Side -->
                    <div class="md:w-1/2 bg-surface/50 border-r border-border relative flex items-center justify-center p-8 overflow-hidden">
                        <!-- Abstract UI for A/B Test -->
                        <div class="bg-white border border-border rounded-xl shadow-sm w-full max-w-[280px] p-4 transform group-hover:scale-105 transition-transform duration-500">
                            <div class="flex items-center justify-between mb-4">
                                <span class="text-[10px] font-semibold text-secondary uppercase tracking-wider">Open Rate Test</span>
                                <span class="text-[10px] text-green-600 bg-green-50 border border-green-100 px-1.5 py-0.5 rounded font-medium">Winner Found</span>
                            </div>
                            
                            <!-- Variant A -->
                            <div class="mb-3 group/item">
                                <div class="flex justify-between text-[11px] mb-1.5">
                                    <span class="text-secondary">Variant A</span>
                                    <span class="font-mono text-secondary">24.8%</span>
                                </div>
                                <div class="h-2 w-full bg-surface border border-border/50 rounded-full overflow-hidden">
                                    <div class="h-full bg-gray-300 rounded-full w-[24%]"></div>
                                </div>
                            </div>

                            <!-- Variant B (Winner) -->
                            <div class="mb-1 group/item">
                                <div class="flex justify-between text-[11px] mb-1.5">
                                    <span class="text-primary font-medium">Variant B</span>
                                    <span class="font-mono text-primary font-medium">62.1%</span>
                                </div>
                                <div class="h-2 w-full bg-surface border border-border/50 rounded-full overflow-hidden relative">
                                    <div class="absolute inset-0 bg-primary w-[62%] rounded-full shadow-[0_0_10px_rgba(15,23,42,0.3)]"></div>
                                    <!-- Shimmer effect -->
                                    <div class="absolute inset-0 w-[62%] bg-gradient-to-r from-transparent via-white/20 to-transparent skew-x-12 animate-shimmer"></div>
                                </div>
                                <div class="mt-2 flex items-center gap-1 text-[10px] text-green-600 font-medium opacity-0 group-hover:opacity-100 transition-opacity">
                                    <iconify-icon icon="solar:star-bold" width="10"></iconify-icon>
                                    Winning variation
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

# Replace lines
final_lines = lines[:start_marker_line] + [new_content + "\n\n"] + lines[end_marker_line:]

with open(file_path, 'w') as f:
    f.writelines(final_lines)

print("Merged successfully")
