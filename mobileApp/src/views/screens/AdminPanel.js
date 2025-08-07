
// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    Text, 
    StatusBar,
    TouchableOpacity} from 'react-native';
import * as React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs'
import Icon from 'react-native-vector-icons/MaterialIcons';

import Dashboard from './HomeScreen/Dashboard';
import Log from './HomeScreen/Log';
import Settings from './HomeScreen/Settings';
import { useFonts } from 'expo-font';


const Tab = createBottomTabNavigator();

const AdminPanel = ({ navigation, route}) => {

  return (

      <Tab.Navigator 

      screenOptions={({ route }) => ({
          tabBarStyle:{
            backgroundColor: "#0A2647",
            // borderTopLeftRadius: 20,
            // borderTopRightRadius: 20,
            height: 58,
          },
          tabBarIcon: ({ color, size }) => {
            let iconName;

            if (route.name === 'Dashboard') {
              iconName ='other-houses';

            } else if (route.name === 'Log') {
              iconName = 'history';
            }
            else if (route.name === 'Settings') {
              iconName = 'manage-accounts';
            }

            // You can return any component that you like here!
            return <Icon name={iconName} size={size} color={color} />;
          },
          tabBarActiveTintColor: '#F2F2F2',
          tabBarInactiveTintColor: 'rgba(130, 170, 227, .8)',
          tabBarLabel:() => {return null},
        })}>
        <Tab.Screen name="Dashboard" component={Dashboard} options={{headerShown: false}} />
        <Tab.Screen name="Log" component={Log} options={{headerShown: false}} />
        <Tab.Screen name="Settings" component={Settings} options={{headerShown: false, }} />
      </Tab.Navigator>

  );
}




export default AdminPanel;

