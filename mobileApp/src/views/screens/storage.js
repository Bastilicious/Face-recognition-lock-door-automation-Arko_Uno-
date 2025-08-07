import React, { useEffect } from "react";
import { View, Text, Button } from "react-native";
import AsyncStorage from "@react-native-async-storage/async-storage";

const ViewAsyncStorageData = () => {
  useEffect(() => {
    // Function to retrieve and display AsyncStorage data
    const displayAsyncStorageData = async () => {
      try {
        const keys = await AsyncStorage.getAllKeys();
        const items = await AsyncStorage.multiGet(keys);
        console.log("AsyncStorage Data:", items);
      } catch (error) {
        console.error("Error retrieving AsyncStorage data:", error);
      }
    };

    displayAsyncStorageData(); // Call the function when the component mounts
  }, []); // Empty dependency array to run only once when the component mounts

  return (
    <View style={{ flex: 1, justifyContent: "center", alignItems: "center" }}>
      <Text>View AsyncStorage Data</Text>
      {/* You can add a button to trigger data retrieval manually if needed */}
    </View>
  );
};

export default ViewAsyncStorageData;
