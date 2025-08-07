// IMPORTS
import * as React from "react";
import { View, Text, Platform, StatusBar } from "react-native";
import { NavigationContainer } from "@react-navigation/native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import { useFonts } from "expo-font";
import Icon from "react-native-vector-icons/MaterialIcons";
import AsyncStorage from "@react-native-async-storage/async-storage";

// PAGES / SCREENS
import Dashboard from "./src/views/screens/HomeScreen/Dashboard";
import ForgotPass from "./src/views/screens/ForgotPass";
import Login from "./src/views/screens/Login";
import Verification from "./src/views/screens/Verification";
import ResetPass from "./src/views/screens/ResetPass";
import AdminPanel from "./src/views/screens/AdminPanel";
import Storage from "./src/views/screens/storage";

import AddAccount from "./src/views/screens/HomeScreen/AddAccount";

// SETTINGS SCREEN
import ChangeEmail from "./src/views/screens/HomeScreen/Settings/ChangeEmail/ChangeEmail";
import ChangePass from "./src/views/screens/HomeScreen/Settings/ChangePass/ChangePass";

const Stack = createNativeStackNavigator();

function App() {
  const [fontsLoaded] = useFonts({
    // CeraPro
    "CeraPro-Regular": require("./assets/fonts/CeraPro-Regular.ttf"),
    "CeraPro-Bold": require("./assets/fonts/CeraPro-Bold.ttf"),
    "CeraPro-Light": require("./assets/fonts/CeraPro-Light.ttf"),
    "CeraPro-Thin": require("./assets/fonts/CeraPro-Thin.ttf"),

    // Lato
    "Lato-Regular": require("./assets/fonts/CeraPro-Regular.ttf"),
    "Lato-Bold": require("./assets/fonts/CeraPro-Bold.ttf"),

    // Load other font variants if needed
  });

  if (!fontsLoaded) {
    return null;
  }


  return (
    <NavigationContainer>
      <StatusBar backgroundColor="#0A2647" translucent={false} />
      <Stack.Navigator
        initialRouteName="Login"
        screenOptions={{
          headerTitle: "",
          headerShadowVisible: false,
          headerStyle: {
            marginTop:
              Platform.OS === "android" ? -StatusBar.currentHeight : 20, // Adjust for Android
          },
        }}
      >
        <Stack.Screen name="Login" component={Login} />
        <Stack.Screen name="ForgotPass" component={ForgotPass} options={{}} />
        <Stack.Screen name="Verification" component={Verification} />
        <Stack.Screen name="ResetPass" component={ResetPass} />
        <Stack.Screen name="Storage" component={Storage} />

        <Stack.Screen
          name="AdminPanel"
          component={AdminPanel}
          options={{ headerBackButtonMenuEnabled: false, headerShown: false }}
        />

        <Stack.Screen
          name="ChangePass"
          component={ChangePass}
          options={{
            headerTitle: "Change Password",
            headerTitleAlign: "center",
            headerTitleStyle: {
              fontFamily: "CeraPro-Regular",
            },

            headerTintColor: "white",
            headerShadowVisible: false,
            headerStyle: {
              backgroundColor: "#0A2647",
              color: "white",
            },
          }}
        />
        <Stack.Screen
          name="ChangeEmail"
          component={ChangeEmail}
          options={{
            headerTitle: "Change Email Address",
            headerTitleAlign: "center",
            headerTitleStyle: {
              fontFamily: "CeraPro-Regular",
            },

            headerTintColor: "white",
            headerShadowVisible: false,
            headerStyle: {
              backgroundColor: "#0A2647",
              color: "white",
            },
          }}
        />

        <Stack.Screen
          name="AddAccount"
          component={AddAccount}
          options={{
            headerTitle: "Add Account",
            headerTitleAlign: "center",
            headerTitleStyle: {
              fontFamily: "CeraPro-Regular",
            },

            headerTintColor: "white",
            headerShadowVisible: false,
            headerStyle: {
              backgroundColor: "#0A2647",
              color: "white",
            },
          }}
        />
      </Stack.Navigator>
    </NavigationContainer>
  );
}

export default App;
