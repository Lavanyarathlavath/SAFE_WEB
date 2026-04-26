// Force data display test
setTimeout(() => {
    console.log('=== FORCE DATA TEST ===');
    
    // Test 1: Direct DOM manipulation
    const aiEl = document.getElementById('aiMultiplier');
    const testsEl = document.getElementById('totalTests');
    const browsersEl = document.getElementById('totalBrowsers');
    
    console.log('Elements found:', {
        aiMultiplier: !!aiEl,
        totalTests: !!testsEl,
        totalBrowsers: !!browsersEl
    });
    
    if (aiEl) aiEl.textContent = '1.65x';
    if (testsEl) testsEl.textContent = '1258';
    if (browsersEl) browsersEl.textContent = '7';
    
    // Test 2: Force API call and data display
    fetch('http://localhost:4500/api/browsers')
        .then(r => r.json())
        .then(data => {
            console.log('Force API data:', data);
            
            // Force top browsers display
            const topDiv = document.getElementById('topBrowsers');
            if (topDiv) {
                topDiv.innerHTML = '';
                data.slice(0, 3).forEach((browser, i) => {
                    const medals = ['🥇', '🥈', '🥉'];
                    const div = document.createElement('div');
                    div.className = 'bg-white rounded-3xl p-8 text-center shadow-sm';
                    div.innerHTML = `
                        <div class="text-6xl mb-4">${medals[i]}</div>
                        <div class="text-3xl font-semibold mb-2">${browser.name}</div>
                        <div class="text-lg text-gray-600 mb-4">${browser.energy} Wh</div>
                    `;
                    topDiv.appendChild(div);
                });
                console.log('Force added top browsers');
            }
            
            // Force comparison page browsers
            const select1 = document.getElementById('browserSelect1');
            const select2 = document.getElementById('browserSelect2');
            if (select1 && select2) {
                select1.innerHTML = '';
                select2.innerHTML = '';
                data.forEach(browser => {
                    [select1, select2].forEach(select => {
                        const div = document.createElement('div');
                        div.className = 'bg-white rounded-2xl p-6 cursor-pointer border-2 border-gray-200';
                        div.innerHTML = `
                            <div class="text-xl font-semibold mb-2">${browser.name}</div>
                            <div class="text-sm text-gray-600">${browser.energy} Wh</div>
                        `;
                        select.appendChild(div);
                    });
                });
                console.log('Force added comparison browsers');
            }
        })
        .catch(e => console.error('Force API error:', e));
        
}, 2000);