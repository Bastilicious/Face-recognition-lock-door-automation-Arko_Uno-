// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    KeyboardAvoidingView,
    TouchableWithoutFeedback,
    Keyboard,
    Text, 
    StatusBar,
    Platform,
    TouchableOpacity} from 'react-native';
import React from 'react';
import AsyncStorage from '@react-native-async-storage/async-storage';

// COMPONENTS
import Input from '../components/input';
import logo from '../../img/lockbg.png';
import Button from '../components/button';
import Loader from '../components/Loader';
import app_api from '../components/api.js';

import AwesomeAlert from "react-native-awesome-alerts";
import { TouchableWithoutFeedbackComponent } from 'react-native';
import react from 'react';
// LOGIN
const Login = ({ navigation }) => {
    // SESSION
    const [token, setToken] = React.useState('');
    console.log("Token:", token);

    
        // CONNECTION ALERT
    const [showErrorAlert, setShowErrorAlert] = React.useState(false);

        // LOGIN VERIFICATION
    const [showVerifyAlert, setshowVerifyAlert] = React.useState(false);
    const [showLoginAlert, setshowLoginAlert] = React.useState(false);

        // LOADER
    const [showLoader, setShowLoader] = React.useState(false);


    // GET VALUE HERE
    const [inputs, setInputs] = React.useState({
        username: '',
        password: '',
    });

    let serverFeedback = null;

    // Error msg
    const [error, setError] = React.useState({});

    // Loader
    const [loading, setLoader] = React.useState(false);

    // VALIDATE
    const validate = () => {
        console.log("validate");
        console.log(inputs);

        let isValid = false;

        if(!inputs.username){
            handleError("Username is required!", "username");
            isValid = false;
        }
        if(!inputs.password){
            handleError("Password is required!", "password");
            isValid = false;
        }
        else{
            isValid = true;
        }

        if(isValid){            
            validateAPI();
        }
    };  

    // REDIRECT
    const validateAPI = async() =>{
        try {
            setShowErrorAlert(false);
            setshowLoginAlert(false);
            setshowVerifyAlert(false);

            console.log("1");
            const response = await fetch(app_api.login_api.baseURL,{
                method: 'POST',
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    username: inputs.username,
                    password: inputs.password,
                }),
            });

            
            console.log("3");
            const data = await response.json();
            console.log(data);
            

            if(data.auth == 'access granted'){
                console.log("4");    
                const authToken = data.name;  
                await AsyncStorage.setItem("sessionToken", authToken);
                setToken(authToken);
                setshowLoginAlert(true);
            }
            else if(data.auth == 'incorrect password'){
                console.log("5");
                setshowVerifyAlert(true);
                serverFeedback = "Incorrect Password";
            }
            else if(data.auth == 'Username Not Found'){
                setshowVerifyAlert(true);
                console.log("6");
                serverFeedback = "Username Not Found";
            }

        } catch (error) {
            console.log("CATCH");
            console.error("Error:", error);
        }
        
    }

    // HANDLES
    const handleOnChange = (text, input) => {
        setInputs((prevState) => ({ ...prevState, [input] : text }));
    }

    const handleError = (text, input) => {
        setError((prevState) => ({ ...prevState, [input] : text }));
    }
    


  return (
    <SafeAreaView
    style={style.container}>
        <Loader visible={loading} text = ""/>
        
        {/* LOGO */}
            <View style={style.logoGroup}>
                <Image style={style.Image} source={logo}/>
            </View>

            
            <KeyboardAvoidingView style={style.formGroup}>
            {/* USERNAME */}
                <Input label="Username" 
                onChangeText={(text) => handleOnChange(text, "username")}
                onFocus={() => handleError(null, "username")}
                error={error.username}
                />
            {/* PASSWORD */}
                <Input label="Password" 
                onChangeText={(text) => handleOnChange(text, "password")} 
                password 
                onFocus={() => handleError(null, "password")}
                error={error.password}
                />

                {/* BUTTON */}
                <View style={style.btnGroup}>
                    <Button title="Login" onPress={validate}/>
                </View>

                {/* FORGOT PASS */}
                <View style={style.forgotGroup}>
                    <TouchableOpacity onPress={() => navigation.navigate('ForgotPass')}>
                        <Text style={style.forgotLink}>Forgot Password?</Text>
                    </TouchableOpacity>
                </View>

                {/* ERROR ALERT */}
                <AwesomeAlert
                    show={showErrorAlert}
                    showProgress={false}
                    title="Connection Error"
                    message={serverFeedback}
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
                    showConfirmButton={true}
                    showCancelButton={true}
                    confirmText="Retry"
                    cancelText="Close"
                    confirmButtonColor="#fa1302"
                    onDismiss={() => {
                        setShowErrorAlert(false);
                    }}
                    onCancelPressed={() => {
                        setShowErrorAlert(false);
                    }}
                    onConfirmPressed={() => {
                        console.log("Error Modal");
                        validateAPI();
                        setShowErrorAlert(false);
                    }}
                    />

                    {/* VERIFICATION ALERT */}
                <AwesomeAlert
                    show={showVerifyAlert}
                    showProgress={false}
                    title="Invalid Credentials"
                    message={serverFeedback}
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
                    showConfirmButton={true}
                    showCancelButton={true}
                    cancelText="Close"
                    confirmText="Retry"
                    confirmButtonColor="#fa1302"
                    onDismiss={() => {
                        setshowVerifyAlert(false);
                    }}
                    onCancelPressed={() => {
                        setshowVerifyAlert(false);
                    }}
                    onConfirmPressed={() => {
                        console.log("Validate Modal");
                        validateAPI();
                        setshowVerifyAlert(false);
                    }}
                    />

                    {/* LOGIN ALERT */}
                <AwesomeAlert
                    show={showLoginAlert}
                    showProgress={false}
                    title="Log In"
                    message='Logged In Successfuly'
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
                        setshowLoginAlert(false);
                    }}
                    onCancelPressed={() => {
                        setshowLoginAlert(false);
                    }}
                    onConfirmPressed={() => {
                        console.log("Login Modal");
                        navigation.navigate("AdminPanel");
                        setshowLoginAlert(false);
                        
                    }}
                    />



            </KeyboardAvoidingView>
    </SafeAreaView>
  );
}

// STYLE SHEET
const style = StyleSheet.create({
    container: {
        backgroundColor: 'white',
        flex: 1,
    },
    logoGroup:{
        alignSelf: 'center',
        margin: 20,
        width: 360,
        height: 204,
    },

    Image:{
        alignSelf: 'center',
        width: "100%",
        height: "100%"
    },

    formGroup:{
        marginTop: 50,
        alignItems: "center",
    },

    btnGroup:{
        alignSelf: 'center',
        marginTop: 15,
        marginBottom: 10,
    },

    forgotGroup:{
        alignItems: "center",
    },

    forgotLink:{
        fontSize: 14,
        color: "#537FE7",
        textDecorationLine: "underline",
        fontFamily: "CeraPro-Regular",
    }
});


export default Login;