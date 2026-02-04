// import logo from './logo.svg';
import './App.css';

// function App() {
//   return (
//     <div className="App">
//       <header className="App-header">
//         <img src={logo} className="App-logo" alt="logo" />
//         <p>
//           Edit <code>src/App.js</code> and save to reload.
//         </p>
//         <a
//           className="App-link"
//           href="https://reactjs.org"
//           target="_blank"
//           rel="noopener noreferrer"
//         >
//           Learn React
//         </a>
//       </header>
//     </div>
//   );
// }

// export default App;


import React from 'react';
import { callSecureApi } from './callSecureApi';

function App() {
  const send = async () => {
    const result = await callSecureApi({
      message: "Hello from React!",
      name: "parasuram",
      age: 21, 
      gender: "male", 
      products: [21, 45, 65, 1]  
    });
    console.log("Server response:", result);
  };
  

  return (
    <div style={{ padding: 20 }}>
      <h1>Secure Request Demo</h1>
      <button onClick={send}>Send Encrypted Request</button>
    </div>
  );
}

export default App;