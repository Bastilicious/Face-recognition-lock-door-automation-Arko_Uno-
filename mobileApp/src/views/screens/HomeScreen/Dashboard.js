// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    Text, 
    StatusBar,
    TouchableOpacity} from 'react-native';
import React from 'react';
import { useRoute } from "@react-navigation/native";
import AsyncStorage from "@react-native-async-storage/async-storage";

// IMPORT COMPONENTS HERE
import profileimg from "../../../img/profile.jpg";
import Icon from 'react-native-vector-icons/MaterialIcons';


// HOME SCREEN
const Dashboard = ({}) => {

  // GET DATA
    const [name, setName] = React.useState(null);
    React.useEffect(() => {
    // Check if a session token exists in AsyncStorage
      AsyncStorage.getItem('sessionToken').then((storedToken) => {
        if (storedToken) {
            setName(storedToken);
        }
      });
    }, []);



  return (
    <SafeAreaView style = {style.container}>
      <ScrollView>

        {/* HEADER */}
        <View style = {style.headerContainer}>

          {/* ICON / IMAGE CONTAINER */}
          <View style = {style.profileContainer}>
              <Image style={style.profile} source= {profileimg}/>
          </View>

          {/* NAME */}
          <View style={style.nameContainer}>
            <Text style={style.name}>{name}</Text>
            <Text style={style.secondary}>Administrator</Text>
          </View>

        </View>

        {/* MAIN DASHBOARD */}
        <View style={style.mainDashboard}>
            
            <View style={style.statCard}>
              <View style={style.user}>
                <Icon style={style.userIcon} name='group' />
              </View>
              <View style={style.title}>
                <Text style={style.textTitle}>User Count</Text>
              </View>
              <View style={style.dataCount}>
                <Text style={style.dataValue}>1000</Text>
              </View>
            </View>

             <View style={style.statCard}>
              <View style={style.user}>
                <Icon style={style.userIcon} name='lock' />
              </View>
              <View style={style.title}>
                <Text style={style.textTitle}>Lock Status</Text>
              </View>
              <View style={style.dataCount}>
                <Text style={style.lock}>Lock</Text>
              </View>
            </View>


          </View>
      </ScrollView>
    </SafeAreaView>
  );
}


const style = StyleSheet.create({
  container:{
      backgroundColor: 'white',
      flex: 1,

  },
  headerContainer:{
      flex: 1,
      backgroundColor: '#0A2647',
      height: 125,
      width: "100%",
      paddingHorizontal: 25,
      // borderBottomLeftRadius: 15,
      // borderBottomRightRadius: 20,
      alignItems: "center",
      flexDirection: "row",
      direction: "ltr",
      justifyContent: "space-between",
  },

  profileContainer:{
    height: 80,
    width: 80,
    overflow: "hidden",
    borderRadius: 50,
  },

  profile:{
    width: 80,
    height: 80,
  },

  nameContainer:{
    flexDirection: "column",
  },

  name:{
    fontFamily: "CeraPro-Regular",
    color: "white",
    justifyContent: "flex-end",
    textAlign: "right",
    fontSize: 24,
    marginVertical: 10,
    marginRight: 10,
  },

  secondary:{
    fontFamily: "CeraPro-Regular",
    color: "white",
    textAlign: "right",
    fontSize: 14,
    marginVertical: 10,
    marginRight: 10,
  },

  mainDashboard:{
    display: 'flex',
    flexDirection: "row",
    marginHorizontal: 15,
    marginVertical: 10,
    justifyContent: "space-between"
  },


  statCard:{
    width: 165,
    margin: 5,
    paddingVertical: 20,
    backgroundColor: "#F2F2F2",
    shadowColor: "#000",
    borderRadius: 10,
    shadowOffset: {
      width: 0,
      height: 5,
    },
    shadowOpacity: 0.85,
    shadowRadius: 5.84,
    elevation: 5,
    alignItems: "center",
    flexDirection: "column",
  },

  user:{
    width: 70,
    height: 70,
    margin: 5,
    backgroundColor: "#D4D4D4",
    borderRadius: 50,
    alignSelf: "center",
    justifyContent: "center",
    alignItems: "center",
    shadowColor: "#000",
    shadowOffset: {
      width: 0,
      height: 7,
    },
    shadowOpacity: 0.55,
    shadowRadius: 5.84,
    elevation: 5,
  },
  
  userIcon:{
    fontSize: 50,
    color: "#0A2647"
  },

  title:{
    margin: 5,
  },

  textTitle:{
    fontFamily: "CeraPro-Regular",
    fontSize: 16,
  },

  dataCount:{
    backgroundColor: "#0A2647",
    width: "50%",
    padding: 5,
    justifyContent: "center",
    borderRadius: 30,
    alignItems: "center",
  },

  dataValue:{
    color: "white",
    fontSize: 16
  },

  lock:{
    fontSize: 16,
    color: "#2df500"
  },

  unlock:{
    fontSize: 16,
    color: "#f51000"
  }
});


export default Dashboard;