// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    Text, 
    TouchableOpacity} from 'react-native';
import React from 'react';

// COMPONENTS
import Input from '../components/input';

import Button from '../components/button';

// FORGOT PASSWORD SCREEN
const ForgotPass = ({navigation}) => {


    // GET VALUE HERE
    const [inputs, setInputs] = React.useState({
        email: '',
    });

    // Error msg
    const [error, setError] = React.useState({});

    // VALIDATE
    const validate = () => {
        console.log("validate");
        console.log(inputs);

        let isValid = false;

        if(!inputs.email){
          handleError("Email Address is required!", "email");
          isValid = false;
        }
        else if(!inputs.email.match(/\S+@\S+\.\S+/)){
          handleError("Email Address is invalid!", "email");
          isValid = false;
        }
        else{
          isValid = true;
        }
        
        if(inputs.otp != "" && isValid == true){
          redirect();
        }

    };


    // OTP
    function generateOTP() {
        let otpCode = '';
        for (let i = 0; i < 6; i++) {
            otpCode += Math.floor(Math.random() * 10); // Generate random digit from 0 to 9
        }
        return otpCode;
    }
    const otpCode = generateOTP();
    


    // SENDS AN EMAIL OTP THEN REDIRECT
    const redirect = () => {

      
      console.log(otpCode);
      navigation.navigate("Verification", { email: inputs.email });



    };

    // HANDLES
    const handleOnChange = (text, input) => {
        setInputs((prevState) => ({ ...prevState, [input] : text }));
    }

    const handleError = (text, input) => {
        setError((prevState) => ({ ...prevState, [input] : text }));
    }


  return (
    <SafeAreaView style={style.container}>

      <View style={style.header}>
        <Text style={style.headerText}>Forgot{"\n"}Password?</Text>
      </View>

      <View style={style.content}>
        <Text style={style.txtContent}>
            Please enter your email address associated in your account and we'll send an email
            verification to reset your password.
        </Text>
      </View>

      {/* EMAIL */}
      <View style={style.formGroup}>
          <Input label="Email Address"
            onChangeText={(text) => handleOnChange(text, "email")}
            onFocus={() => handleError(null, "email")}
            error={error.email}
          />
      </View>

       {/* BUTTON */}
      <View style={style.btnGroup}>
          <Button title="Continue" onPress={validate} />
      </View>
      

    </SafeAreaView>
  );
}

const style = StyleSheet.create({
  container:{
      backgroundColor: 'white',
      flex: 1,
      padding: 15,
  },

  header:{
      marginVertical: 20,
      marginHorizontal: 5,

  },

  content:{
      marginVertical: 15,
      marginHorizontal: 5,
      
  },

  formGroup:{
    alignItems: "center",
    justifyContent: "center,"
  },
  txtContent:{
      fontSize: 14,
      fontFamily: "CeraPro-Light",
      lineHeight: 20,

  },

  headerText:{
      fontFamily: "CeraPro-Regular",
      fontSize: 36,

  },

  btnGroup:{
      alignSelf: "center",
      marginTop: 10,
  }
});

export default ForgotPass;