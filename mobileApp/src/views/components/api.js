// API


const app_api = {
    login_api:{
        baseURL: "http://192.168.1.5:8000/login",
        headers: {
            "Content-Type": "application/json",
            // Add other headers if needed
        },
    },

    getData_api:{
        baseURL: "http://192.168.1.5:8000",
        headers: {
            "Content-Type": "application/json",
            // Add other headers if needed
        },
    }
    
};

export default app_api;