const API_URL = 'http://localhost:4500/api';
let browsersData = [];
let selectedBrowser1 = null;
let selectedBrowser2 = null;
let comparisonChart = null;
let rawData = [];

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('Page loaded, initializing...');
    loadAllData();
    setupNavigation();
    setupUserTestForm();
});

// Load all data
async function loadAllData() {
    try {
        console.log('Loading data from API...');
        
        // Load browsers
        const browsersRes = await fetch(`${API_URL}/browsers`);
        if (!browsersRes.ok) throw new Error('Browsers API failed');
        browsersData = await browsersRes.json();
        console.log('Browsers loaded:', browsersData.length, 'browsers');
        
        // Load stats
        const statsRes = await fetch(`${API_URL}/stats`);
        if (!statsRes.ok) throw new Error('Stats API failed');
        const stats = await statsRes.json();
        console.log('Stats loaded:', stats);
        
        // Load AI comparison
        const compRes = await fetch(`${API_URL}/comparison`);
        if (!compRes.ok) throw new Error('Comparison API failed');
        const comparison = await compRes.json();
        console.log('Comparison loaded:', comparison);
        
        // Load raw data
        const rawRes = await fetch(`${API_URL}/raw-data`);
        if (!rawRes.ok) throw new Error('Raw data API failed');
        rawData = await rawRes.json();
        console.log('Raw data loaded:', rawData.length, 'records');
        
        // Render all pages with error checking
        console.log('Rendering home page...');
        renderHomePage(stats, comparison);
        console.log('Rendering compare page...');
        renderComparePage();
        console.log('Rendering research page...');
        renderResearchPage();
        console.log('Rendering data explorer...');
        renderDataExplorer();
        
        console.log('All data loaded successfully!');
        
    } catch (error) {
        console.error('Error loading data:', error);
        alert('Error loading data. Check console for details.');
    }
}

// Render home page
function renderHomePage(stats, comparison) {
    console.log('Rendering home page with stats:', stats, 'comparison:', comparison);
    
    // Check if elements exist
    const aiMultiplierEl = document.getElementById('aiMultiplier');
    const totalTestsEl = document.getElementById('totalTests');
    const totalBrowsersEl = document.getElementById('totalBrowsers');
    const totalEnginesEl = document.getElementById('totalEngines');
    const topBrowsersDiv = document.getElementById('topBrowsers');
    
    if (!aiMultiplierEl) {
        console.error('aiMultiplier element not found');
        return;
    }
    
    // AI Multiplier
    const multiplier = comparison.multiplier || 0;
    aiMultiplierEl.textContent = multiplier + 'x';
    console.log('Set AI multiplier to:', multiplier + 'x');
    
    // Stats
    if (totalTestsEl) {
        totalTestsEl.textContent = stats.total_tests || 0;
        console.log('Set total tests to:', stats.total_tests);
    }
    if (totalBrowsersEl) {
        totalBrowsersEl.textContent = stats.browsers || 0;
        console.log('Set total browsers to:', stats.browsers);
    }
    if (totalEnginesEl) {
        totalEnginesEl.textContent = stats.search_engines || 0;
        console.log('Set total engines to:', stats.search_engines);
    }
    
    // Top 3 browsers
    if (!topBrowsersDiv) {
        console.error('topBrowsers element not found');
        return;
    }
    
    topBrowsersDiv.innerHTML = '';
    
    const medals = ['🥇', '🥈', '🥉'];
    const labels = ['Most Efficient', 'Runner Up', 'Third Place'];
    
    console.log('Rendering top browsers:', browsersData.slice(0, 3));
    
    browsersData.slice(0, 3).forEach((browser, index) => {
        const card = document.createElement('div');
        card.className = 'bg-white rounded-3xl p-8 text-center shadow-sm hover:shadow-xl transition cursor-pointer';
        card.innerHTML = `
            <div class="text-6xl mb-4">${medals[index]}</div>
            <div class="text-3xl font-semibold mb-2">${browser.name}</div>
            <div class="text-lg text-gray-600 mb-4">${browser.energy} Wh</div>
            <div class="text-sm text-gray-500">${labels[index]}</div>
        `;
        topBrowsersDiv.appendChild(card);
        console.log('Added browser card:', browser.name, browser.energy + ' Wh');
    });
}

// Render compare page
function renderComparePage() {
    console.log('Rendering compare page...');
    
    const select1 = document.getElementById('browserSelect1');
    const select2 = document.getElementById('browserSelect2');
    
    select1.innerHTML = '';
    select2.innerHTML = '';
    
    browsersData.forEach(browser => {
        // Create card for selector 1
        const card1 = document.createElement('div');
        card1.className = 'bg-white rounded-2xl p-6 cursor-pointer border-2 border-gray-200 hover:border-purple-600 transition';
        card1.innerHTML = `
            <div class="text-xl font-semibold mb-2">${browser.name}</div>
            <div class="text-sm text-gray-600">${browser.energy} Wh</div>
        `;
        card1.onclick = () => selectBrowser(browser, 1, card1);
        select1.appendChild(card1);
        
        // Create card for selector 2
        const card2 = document.createElement('div');
        card2.className = 'bg-white rounded-2xl p-6 cursor-pointer border-2 border-gray-200 hover:border-purple-600 transition';
        card2.innerHTML = `
            <div class="text-xl font-semibold mb-2">${browser.name}</div>
            <div class="text-sm text-gray-600">${browser.energy} Wh</div>
        `;
        card2.onclick = () => selectBrowser(browser, 2, card2);
        select2.appendChild(card2);
    });
}

function selectBrowser(browser, selectNum, element) {
    console.log(`Selected browser ${selectNum}:`, browser.name);
    
    if (selectNum === 1) {
        // Remove previous selection
        document.querySelectorAll('#browserSelect1 > div').forEach(el => {
            el.classList.remove('border-purple-600', 'bg-purple-50');
            el.classList.add('border-gray-200');
        });
        element.classList.remove('border-gray-200');
        element.classList.add('border-purple-600', 'bg-purple-50');
        selectedBrowser1 = browser;
    } else {
        document.querySelectorAll('#browserSelect2 > div').forEach(el => {
            el.classList.remove('border-purple-600', 'bg-purple-50');
            el.classList.add('border-gray-200');
        });
        element.classList.remove('border-gray-200');
        element.classList.add('border-purple-600', 'bg-purple-50');
        selectedBrowser2 = browser;
    }
    
    if (selectedBrowser1 && selectedBrowser2) {
        showComparison();
    }
}

function showComparison() {
    console.log('Showing comparison:', selectedBrowser1.name, 'vs', selectedBrowser2.name);
    
    const resultsDiv = document.getElementById('comparisonResults');
    const cardsDiv = document.getElementById('comparisonCards');
    resultsDiv.classList.remove('hidden');
    
    const winner = selectedBrowser1.energy < selectedBrowser2.energy ? 1 : 2;
    
    const card1Class = winner === 1 
        ? 'bg-gradient-to-br from-purple-600 to-indigo-700 text-white' 
        : 'bg-white border border-gray-200';
    const card2Class = winner === 2 
        ? 'bg-gradient-to-br from-purple-600 to-indigo-700 text-white' 
        : 'bg-white border border-gray-200';
    
    cardsDiv.innerHTML = `
        <div class="${card1Class} rounded-3xl p-10 shadow-xl">
            ${winner === 1 ? '<div class="text-sm uppercase tracking-widest font-semibold opacity-90 mb-4">🏆 Winner</div>' : ''}
            <div class="text-5xl font-bold mb-8">${selectedBrowser1.name}</div>
            <div class="space-y-4 text-lg">
                <div class="flex justify-between">
                    <span ${winner === 1 ? 'class="opacity-90"' : ''}>Energy</span>
                    <span class="font-semibold">${selectedBrowser1.energy} Wh</span>
                </div>
                <div class="flex justify-between">
                    <span ${winner === 1 ? 'class="opacity-90"' : ''}>Privacy</span>
                    <span class="font-semibold">${selectedBrowser1.privacy}/10</span>
                </div>
                <div class="flex justify-between">
                    <span ${winner === 1 ? 'class="opacity-90"' : ''}>Security</span>
                    <span class="font-semibold">${selectedBrowser1.security}/10</span>
                </div>
                <div class="flex justify-between">
                    <span ${winner === 1 ? 'class="opacity-90"' : ''}>Sustainability</span>
                    <span class="font-semibold">${selectedBrowser1.sustainability}/10</span>
                </div>
            </div>
        </div>
        <div class="${card2Class} rounded-3xl p-10 shadow-xl">
            ${winner === 2 ? '<div class="text-sm uppercase tracking-widest font-semibold opacity-90 mb-4">🏆 Winner</div>' : ''}
            <div class="text-5xl font-bold mb-8">${selectedBrowser2.name}</div>
            <div class="space-y-4 text-lg">
                <div class="flex justify-between">
                    <span ${winner === 2 ? 'class="opacity-90"' : ''}>Energy</span>
                    <span class="font-semibold">${selectedBrowser2.energy} Wh</span>
                </div>
                <div class="flex justify-between">
                    <span ${winner === 2 ? 'class="opacity-90"' : ''}>Privacy</span>
                    <span class="font-semibold">${selectedBrowser2.privacy}/10</span>
                </div>
                <div class="flex justify-between">
                    <span ${winner === 2 ? 'class="opacity-90"' : ''}>Security</span>
                    <span class="font-semibold">${selectedBrowser2.security}/10</span>
                </div>
                <div class="flex justify-between">
                    <span ${winner === 2 ? 'class="opacity-90"' : ''}>Sustainability</span>
                    <span class="font-semibold">${selectedBrowser2.sustainability}/10</span>
                </div>
            </div>
        </div>
    `;
    
    renderComparisonChart();
    
    // Smooth scroll to results
    setTimeout(() => {
        resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 100);
}

function renderComparisonChart() {
    const ctx = document.getElementById('comparisonChart');
    if (comparisonChart) {
        comparisonChart.destroy();
    }
    
    // Calculate energy efficiency score (inverse - lower energy is better)
    const maxEnergy = Math.max(...browsersData.map(b => b.energy));
    const energyScore1 = ((maxEnergy - selectedBrowser1.energy) / maxEnergy) * 100;
    const energyScore2 = ((maxEnergy - selectedBrowser2.energy) / maxEnergy) * 100;
    
    comparisonChart = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['Energy Efficiency', 'Privacy', 'Security', 'Sustainability'],
            datasets: [{
                label: selectedBrowser1.name,
                data: [
                    energyScore1,
                    selectedBrowser1.privacy * 10,
                    selectedBrowser1.security * 10,
                    selectedBrowser1.sustainability * 10
                ],
                borderColor: 'rgb(102, 126, 234)',
                backgroundColor: 'rgba(102, 126, 234, 0.2)',
                borderWidth: 2
            }, {
                label: selectedBrowser2.name,
                data: [
                    energyScore2,
                    selectedBrowser2.privacy * 10,
                    selectedBrowser2.security * 10,
                    selectedBrowser2.sustainability * 10
                ],
                borderColor: 'rgb(118, 75, 162)',
                backgroundColor: 'rgba(118, 75, 162, 0.2)',
                borderWidth: 2
            }]
        },
        options: {
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        stepSize: 20
                    }
                }
            },
            plugins: {
                legend: {
                    position: 'top',
                }
            }
        }
    });
}

// Render research page
function renderResearchPage() {
    console.log('Rendering research page...');
    
    const privacyDiv = document.getElementById('privacyScores');
    const securityDiv = document.getElementById('securityScores');
    const sustainabilityDiv = document.getElementById('sustainabilityScores');
    
    privacyDiv.innerHTML = '';
    securityDiv.innerHTML = '';
    sustainabilityDiv.innerHTML = '';
    
    // Sort by score for each category
    const byPrivacy = [...browsersData].sort((a, b) => b.privacy - a.privacy);
    const bySecurity = [...browsersData].sort((a, b) => b.security - a.security);
    const bySustainability = [...browsersData].sort((a, b) => b.sustainability - a.sustainability);
    
    byPrivacy.forEach(browser => {
        privacyDiv.innerHTML += `
            <div class="text-center">
                <div class="text-3xl font-bold text-purple-600 mb-1">${browser.privacy}/10</div>
                <div class="text-sm text-gray-600">${browser.name}</div>
            </div>
        `;
    });
    
    bySecurity.forEach(browser => {
        securityDiv.innerHTML += `
            <div class="text-center">
                <div class="text-3xl font-bold text-purple-600 mb-1">${browser.security}/10</div>
                <div class="text-sm text-gray-600">${browser.name}</div>
            </div>
        `;
    });
    
    bySustainability.forEach(browser => {
        sustainabilityDiv.innerHTML += `
            <div class="text-center">
                <div class="text-3xl font-bold text-purple-600 mb-1">${browser.sustainability}/10</div>
                <div class="text-sm text-gray-600">${browser.name}</div>
            </div>
        `;
    });
}

// Render data explorer
function renderDataExplorer() {
    console.log('Rendering data explorer...');
    
    // Populate filters
    const browsers = [...new Set(rawData.map(d => d.browser))];
    const engines = [...new Set(rawData.map(d => d.engine))];
    
    const browserFilter = document.getElementById('filterBrowser');
    const engineFilter = document.getElementById('filterEngine');
    
    browsers.forEach(b => {
        const opt = document.createElement('option');
        opt.value = b;
        opt.textContent = b.charAt(0).toUpperCase() + b.slice(1);
        browserFilter.appendChild(opt);
    });
    
    engines.forEach(e => {
        const opt = document.createElement('option');
        opt.value = e;
        opt.textContent = e.charAt(0).toUpperCase() + e.slice(1);
        engineFilter.appendChild(opt);
    });
    
    // Setup filter listeners
    browserFilter.addEventListener('change', filterData);
    document.getElementById('filterEngine').addEventListener('change', filterData);
    document.getElementById('filterAI').addEventListener('change', filterData);
    
    // Initial render
    renderDataTable(rawData);
}

function filterData() {
    const browserFilter = document.getElementById('filterBrowser').value;
    const engineFilter = document.getElementById('filterEngine').value;
    const aiFilter = document.getElementById('filterAI').value;
    
    let filtered = rawData;
    
    if (browserFilter) {
        filtered = filtered.filter(d => d.browser === browserFilter);
    }
    if (engineFilter) {
        filtered = filtered.filter(d => d.engine === engineFilter);
    }
    if (aiFilter !== '') {
        const aiValue = aiFilter === 'true';
        filtered = filtered.filter(d => d.ai === aiValue);
    }
    
    renderDataTable(filtered);
}

function renderDataTable(data) {
    const tbody = document.getElementById('dataTableBody');
    tbody.innerHTML = '';
    
    if (data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="px-6 py-8 text-center text-gray-500">No data found</td></tr>';
        return;
    }
    
    data.forEach(row => {
        const tr = document.createElement('tr');
        tr.className = 'hover:bg-gray-50';
        tr.innerHTML = `
            <td class="px-6 py-4 text-sm">${row.id}</td>
            <td class="px-6 py-4 text-sm font-medium">${row.browser.charAt(0).toUpperCase() + row.browser.slice(1)}</td>
            <td class="px-6 py-4 text-sm">${row.engine}</td>
            <td class="px-6 py-4 text-sm">${row.ai ? '<span class="text-green-600">✓ Yes</span>' : '<span class="text-gray-400">—</span>'}</td>
            <td class="px-6 py-4 text-sm font-semibold">${row.energy.toFixed(2)}</td>
            <td class="px-6 py-4 text-sm">${row.cpu_mean.toFixed(1)}%</td>
            <td class="px-6 py-4 text-sm">${row.memory_mb.toFixed(0)} MB</td>
        `;
        tbody.appendChild(tr);
    });
}

// Navigation
function setupNavigation() {
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const page = e.target.getAttribute('href').substring(1);
            showPage(page);
        });
    });
}

function showPage(pageName) {
    console.log('Showing page:', pageName);
    
    // Hide all pages
    document.querySelectorAll('.page').forEach(page => {
        page.classList.add('hidden');
    });
    
    // Show selected page
    const selectedPage = document.getElementById(pageName);
    if (selectedPage) {
        selectedPage.classList.remove('hidden');
    }
    
    // Update nav links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('text-gray-900', 'font-medium');
        link.classList.add('text-gray-600');
    });
    
    const activeLink = document.querySelector(`[href="#${pageName}"]`);
    if (activeLink) {
        activeLink.classList.remove('text-gray-600');
        activeLink.classList.add('text-gray-900', 'font-medium');
    }
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}


// ============================================
// USER TESTING FUNCTIONALITY
// ============================================

window.runLiveTest = async function() {
    const browser1 = document.getElementById('browser1').value;
    const engine1 = document.getElementById('engine1').value;
    const browser2 = document.getElementById('browser2').value;
    const engine2 = document.getElementById('engine2').value;
    const query = document.getElementById('testQuery').value;
    
    if (!browser1 || !engine1 || !browser2 || !engine2 || !query) {
        alert('Please fill all fields');
        return;
    }
    
    // Show progress
    document.getElementById('testProgress').classList.remove('hidden');
    document.getElementById('testResults').classList.add('hidden');
    document.getElementById('runTestBtn').disabled = true;
    
    try {
        // Run both tests in parallel
        document.getElementById('progress1').textContent = `Test 1: Launching ${browser1}...`;
        document.getElementById('progress2').textContent = `Test 2: Launching ${browser2}...`;
        
        const [result1, result2] = await Promise.all([
            fetch('/api/run-test', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({browser: browser1, search_engine: engine1, query})
            }).then(r => r.json()),
            
            fetch('/api/run-test', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({browser: browser2, search_engine: engine2, query})
            }).then(r => r.json())
        ]);
        
        if (result1.success && result2.success) {
            displayComparisonResults(result1, result2, browser1, engine1, browser2, engine2);
        } else {
            alert('One or both tests failed: ' + (result1.error || result2.error));
        }
        
    } catch (error) {
        alert('Error: ' + error.message);
    } finally {
        document.getElementById('testProgress').classList.add('hidden');
        document.getElementById('runTestBtn').disabled = false;
    }
}

function setupUserTestForm() {
    // Form setup is now handled by onclick
    console.log('User test form ready');
}

function displayComparisonResults(result1, result2, browser1, engine1, browser2, engine2) {
    // Update titles
    document.getElementById('result1Title').textContent = `${browser1} + ${engine1}`;
    document.getElementById('result2Title').textContent = `${browser2} + ${engine2}`;
    
    // Display Test 1 results
    document.getElementById('result1Energy').textContent = result1.metrics.energy_wh + ' Wh';
    document.getElementById('result1CPU').textContent = result1.metrics.cpu_mean + '%';
    document.getElementById('result1Memory').textContent = result1.metrics.memory_mb + ' MB';
    document.getElementById('result1Network').textContent = result1.metrics.network_mb + ' MB';
    document.getElementById('result1Duration').textContent = result1.duration + 's';
    document.getElementById('result1AI').textContent = result1.ai_detected ? 'Yes ✓' : 'No';
    
    // Display Test 2 results
    document.getElementById('result2Energy').textContent = result2.metrics.energy_wh + ' Wh';
    document.getElementById('result2CPU').textContent = result2.metrics.cpu_mean + '%';
    document.getElementById('result2Memory').textContent = result2.metrics.memory_mb + ' MB';
    document.getElementById('result2Network').textContent = result2.metrics.network_mb + ' MB';
    document.getElementById('result2Duration').textContent = result2.duration + 's';
    document.getElementById('result2AI').textContent = result2.ai_detected ? 'Yes ✓' : 'No';
    
    // Determine winner based on energy efficiency
    const energy1 = result1.metrics.energy_wh;
    const energy2 = result2.metrics.energy_wh;
    const winner = energy1 < energy2 ? 1 : 2;
    const winnerName = winner === 1 ? `${browser1} + ${engine1}` : `${browser2} + ${engine2}`;
    const efficiency = Math.abs(((energy1 - energy2) / Math.max(energy1, energy2)) * 100).toFixed(1);
    
    document.getElementById('winnerText').textContent = 
        `${winnerName} is ${efficiency}% more energy efficient!`;
    
    // Highlight winner card
    if (winner === 1) {
        document.getElementById('result1Card').classList.add('ring-4', 'ring-yellow-400');
        document.getElementById('result2Card').classList.remove('ring-4', 'ring-yellow-400');
    } else {
        document.getElementById('result2Card').classList.add('ring-4', 'ring-yellow-400');
        document.getElementById('result1Card').classList.remove('ring-4', 'ring-yellow-400');
    }
    
    // Create comparison chart
    createComparisonChart(result1, result2, browser1, engine1, browser2, engine2);
    
    // Show results
    document.getElementById('testResults').classList.remove('hidden');
}

function createComparisonChart(result1, result2, browser1, engine1, browser2, engine2) {
    const ctx = document.getElementById('comparisonChart');
    
    if (window.comparisonChartInstance) {
        window.comparisonChartInstance.destroy();
    }
    
    window.comparisonChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Energy (Wh)', 'CPU (%)', 'Memory (MB)', 'Network (MB)', 'Duration (s)'],
            datasets: [{
                label: `${browser1} + ${engine1}`,
                data: [
                    result1.metrics.energy_wh,
                    result1.metrics.cpu_mean,
                    result1.metrics.memory_mb / 100,
                    result1.metrics.network_mb,
                    result1.duration
                ],
                backgroundColor: 'rgba(147, 51, 234, 0.7)',
                borderColor: 'rgba(147, 51, 234, 1)',
                borderWidth: 2
            }, {
                label: `${browser2} + ${engine2}`,
                data: [
                    result2.metrics.energy_wh,
                    result2.metrics.cpu_mean,
                    result2.metrics.memory_mb / 100,
                    result2.metrics.network_mb,
                    result2.duration
                ],
                backgroundColor: 'rgba(99, 102, 241, 0.7)',
                borderColor: 'rgba(99, 102, 241, 1)',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                },
                title: {
                    display: true,
                    text: 'Live Test Comparison',
                    font: { size: 18 }
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

