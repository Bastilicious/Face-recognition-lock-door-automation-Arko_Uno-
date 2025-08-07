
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
import profileimg from "../../../img/profile.jpg";
import Icon from 'react-native-vector-icons/MaterialIcons';
import AsyncStorage from "@react-native-async-storage/async-storage";

import AwesomeAlert from "react-native-awesome-alerts";



const Settings = ({ navigation }) =>{

    const [showAlert, setShowAlert] = React.useState(false);
    const [showConfirmAlert, setConfirmAlert] = React.useState(false);
    const logOut = async () =>{
        await AsyncStorage.clear();

        setTimeout(() => {
          setConfirmAlert(true);
        }, 500);
        
    };


    return(
        <SafeAreaView style={style.container}>
            <View style={style.header}>

                <View style = {style.profileContainer}>
                    <Image style={style.profile} source= {profileimg}/>   
                </View>
            
                <Text style={style.headerText}>Admin Name</Text>
                
            </View>
            <View style={style.menu}>

                {/* MENU LIST */}
                {/* <TouchableOpacity style={style.menulist}>
                    <View style={style.iconContainer}>
                        <Icon style={style.icon} name='edit' />
                    </View>
                    <View style={style.menuTextContainer}>
                        <Text style={style.menuText}>Edit Account</Text>
                    </View>
                </TouchableOpacity> */}

                {/* <TouchableOpacity style={style.menulist} onPress={() => navigation.navigate('AddAccount')}>
                    <View style={style.iconContainer}>
                        <Icon style={style.icon} name='person-add' />
                    </View>
                    <View style={style.menuTextContainer}>
                        <Text style={style.menuText}>Add Account</Text>
                    </View>
                </TouchableOpacity> */}

                <TouchableOpacity style={style.menulist} onPress={() => navigation.navigate("ChangePass")}>
                    <View style={style.iconContainer}>
                        <Icon style={style.icon} name='key' />
                    </View>
                    <View style={style.menuTextContainer}>
                        <Text style={style.menuText}>Change Password</Text>
                    </View>
                </TouchableOpacity>

                <TouchableOpacity style={style.menulist} onPress={() => navigation.navigate("ChangeEmail")}>
                    <View style={style.iconContainer}>
                        <Icon style={style.icon} name='mail' />
                    </View>
                    <View style={style.menuTextContainer}>
                        <Text style={style.menuText}>Change Email</Text>
                    </View>
                </TouchableOpacity>

                <TouchableOpacity onPress={() => setShowAlert(!showAlert)} style={style.menulist}>
                    <View style={style.iconContainer}>
                        <Icon style={style.icon} name='logout' />
                    </View>
                    <View style={style.menuTextContainer}>
                        <Text style={style.Logout} color="">Log out</Text>
                    </View>
                </TouchableOpacity>

                {/* ALERT */}
                <AwesomeAlert
                    show={showAlert}
                    showProgress={false}
                    title="Log Out"
                    message="Are you sure you want to log out?"
                    titleStyle={{
                        fontFamily: "CeraPro-Bold",
                        fontSize: 18,
                    }}  
                    messageStyle={{
                        fontFamily: "CeraPro-Regular",
                        fontSize: 16,
                    }}
                    actionContainerStyle={{
                        fontFamily: "CeraPro-Regular",
                        fontSize: 16,
                    }}
                    style={style.modal}
                    closeOnTouchOutside={true}
                    closeOnHardwareBackPress={false}
                    showCancelButton={true}
                    showConfirmButton={true}
                    cancelText="Cancel"
                    confirmText="Log out"
                    confirmButtonColor="#fa1302"
                    onDismiss={() => {
                        setShowAlert(false);
                    }}
                    onCancelPressed={() => {
                        setShowAlert(false);
                    }}
                    onConfirmPressed={() => {   
                        setShowAlert(false);
                        console.log("logout");
                        logOut();
                    }}
                    />

                    {/* ALERT */}
                <AwesomeAlert
                    show={showConfirmAlert}
                    showProgress={false}
                    title="Log Out"
                    message="Log Out Successfully"
                    titleStyle={{
                        fontFamily: "CeraPro-Bold",
                        fontSize: 18,
                    }}  
                    messageStyle={{
                        fontFamily: "CeraPro-Regular",
                        fontSize: 16,
                    }}
                    actionContainerStyle={{
                        fontFamily: "CeraPro-Regular",
                        fontSize: 16,
                    }}
                    style={style.modal}
                    closeOnTouchOutside={true}
                    closeOnHardwareBackPress={false}
                    showCancelButton={false}
                    showConfirmButton={true}
                    confirmText="Ok"
                    confirmButtonColor="#1a9c00"
                    onDismiss={() => {
                        setShowAlert(false);
                    }}
                    onCancelPressed={() => {
                        setShowAlert(false);
                    }}
                    onConfirmPressed={() => {
                        navigation.navigate("Login");
                        setConfirmAlert(false);
                    }}
                    />

            </View>
        </SafeAreaView>
    )
};

const style = StyleSheet.create({
    container:{
        backgroundColor: 'white',
        flex: 1,
    },
    header:{
        width: "100%",
        height: 200,
        backgroundColor: "#0A2647",
        justifyContent: "center",
        alignItems: "center",
    },
    
    headerText:{
        fontFamily: "CeraPro-Regular",
        fontSize: 20,
        color: "white",
        margin: 10,
    },


    profileContainer:{
        height: 100,
        width: 100,
        overflow: "hidden",
        borderRadius: 50,
        alignContent: "center"
    },

    profile:{
        width: 100,
        height: 100,
    },


    menu:{
        marginHorizontal: 25,
        marginVertical: 15,
        flexDirection: "column",

    },

    menulist:{
        flexDirection: "row",
        justifyContent: "flex-start",
        paddingVertical: 15,
    },

    iconContainer:{
        marginRight: 16,
        backgroundColor: "#0A2647",
        padding: 5,
        borderRadius: 50,

    },
    icon:{
        fontSize: 20,
        color: "white"
    },

    menuTextContainer:{
        alignSelf: "center",
        justifyContent: "center",
        justifyContent: "flex-start",
        direction: "ltr"
    },

    menuText:{
        fontSize: 20,
        fontFamily: "CeraPro-Regular",
    },


    Logout:{
        fontSize: 20,
        fontFamily: "CeraPro-Regular",
        color: "red",
    }
})

export default Settings;