const problemSelect = document.getElementById('problem-select');
const algorithmSelect = document.getElementById('algorithm-select');
const runButton = document.getElementById('run-button');
const resultsContainer = document.getElementById('results');

// Fetch and populate the list of problem IDs
async function fetchProblems() {
    try {
        // The API endpoint is now relative to the root URL
        const response = await fetch('/api/problems');
        const problemIds = await response.json();
        
        problemIds.forEach(id => {
            const option = document.createElement('option');
            option.value = id;
            option.textContent = `Problem ID: ${id}`;
            problemSelect.appendChild(option);
        });
    } catch (error) {
        resultsContainer.innerHTML = `<p style="color:red;">Error fetching problems. Is the backend server running?</p>`;
        console.error('Error fetching problems:', error);
    }
}

// Run the selected algorithm and display results
async function runAlgorithm() {
    const problemId = problemSelect.value;
    const algorithm = algorithmSelect.value;
    
    if (!problemId) {
        resultsContainer.innerHTML = '<p style="color:red;">Please select a problem.</p>';
        return;
    }
    
    resultsContainer.innerHTML = '<p>Running algorithm...</p>';
    runButton.disabled = true;
    
    try {
        const response = await fetch('/api/run_algorithm', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ problemId, algorithm })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            resultsContainer.innerHTML = `
                <div class="result-item">
                    <h3>${algorithm.toUpperCase()} Algorithm</h3>
                    <p><strong>Total Value:</strong> ${data.totalValue}</p>
                    <p><strong>Runtime:</strong> ${data.runtime} seconds</p>
                    <p><strong>Solution:</strong> [${data.solution.join(', ')}]</p>
                </div>
            `;
        } else {
            resultsContainer.innerHTML = `<p style="color:red;">Error: ${data.error}</p>`;
        }
    } catch (error) {
        resultsContainer.innerHTML = `<p style="color:red;">Error connecting to the server.</p>`;
        console.error('Error:', error);
    } finally {
        runButton.disabled = false;
    }
}

// Event Listeners
runButton.addEventListener('click', runAlgorithm);
window.onload = fetchProblems;

// const problemSelect = document.getElementById('problem-select');
// const runButton = document.getElementById('run-button');
// const resultsContainer = document.getElementById('results');

// // Fetch and populate the list of problem IDs
// async function fetchProblems() {
//     try {
//         const response = await fetch('/api/problems');
//         const problemIds = await response.json();
        
//         // Populate the dropdown with fetched IDs
//         problemIds.forEach(id => {
//             const option = document.createElement('option');
//             option.value = id;
//             option.textContent = `Problem ID: ${id}`;
//             problemSelect.appendChild(option);
//         });
//     } catch (error) {
//         // If this fails, the server isn't running or the database is empty
//         resultsContainer.innerHTML = `<p style="color:red;">Error fetching problems. Is the backend server running?</p>`;
//         console.error('Error fetching problems:', error);
//     }
// }

// // Function to run ALL algorithms for comparison
// async function runComparison() {
//     const problemId = problemSelect.value;
    
//     if (!problemId) {
//         resultsContainer.innerHTML = '<p style="color:red;">Please select a problem.</p>';
//         return;
//     }
    
//     resultsContainer.innerHTML = '<p>Running ALL algorithms for comparison...</p>';
//     runButton.disabled = true;
    
//     try {
//         // Calls the comparison API endpoint
//         const response = await fetch('/api/run_comparison', { 
//             method: 'POST',
//             headers: { 'Content-Type': 'application/json' },
//             body: JSON.stringify({ problemId })
//         });
        
//         const data = await response.json();
        
//         if (response.ok) {
//             let resultsHtml = '<h2>Comparison Results (All Approaches)</h2>';
            
//             // Loop through all 4 results and format the output
//             data.results.forEach(result => {
//                 // Determine if this result is the overall best (optimized solution)
//                 const isBest = result.algorithm === data.best_algorithm ? 'best-result' : '';
//                 resultsHtml += `
//                     <div class="result-item ${isBest}">
//                         <h3>${result.algorithm.toUpperCase()} ${isBest ? '(Optimized Solution)' : ''}</h3>
//                         <p><strong>Total Value:</strong> ${result.totalValue}</p>
//                         <p><strong>Runtime:</strong> ${result.runtime} seconds</p>
//                         <p><strong>Solution:</strong> [${result.solution.map(s => String(s)).join(', ')}]</p>
//                     </div>
//                 `;
//             });
//             resultsContainer.innerHTML = resultsHtml;
//         } else {
//             // Handles specific server errors (e.g., Problem not found)
//             resultsContainer.innerHTML = `<p style="color:red;">Error from Server: ${data.error}</p>`;
//         }
//     } catch (error) {
//         // Handles network errors
//         resultsContainer.innerHTML = `<p style="color:red;">Error connecting to the server. Check the terminal.</p>`;
//         console.error('Error:', error);
//     } finally {
//         runButton.disabled = false;
//     }
// }

// // Event Listeners: Call runComparison when the button is clicked
// runButton.addEventListener('click', runComparison);
// window.onload = fetchProblems; // Populate the dropdown on page load