// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    StatusBar,
    Text, 
    TouchableOpacity} from 'react-native';
import React from 'react';
import { useRoute } from "@react-navigation/native";

// COMPONENTS
import Input from '../../../../components/input';
import Button from '../../../../components/button';

// CHANGE PASSWORD SCREEN
const ChangePass = ({navigation}) => {
    


    // GET VALUE HERE
    const [inputs, setInputs] = React.useState({
        password: '',
        confirmpassword: '',
    });

    // Error msg
    const [error, setError] = React.useState({});

    // VALIDATE
    const validate = () => {
        console.log("validate");
        console.log(inputs);

        let isValid = false;

        if(!inputs.password){
            handleError("New Password is required!", "password");
            isValid = false;
        }else if(inputs.password.length < 8 == true){
            handleError("Password must be atleast 8 characters!", "password");
            isValid = false;
        }
        if(!inputs.confirmpassword){
            handleError("Confirm New Password is required!", "confirmpassword");
            isValid = false;
        }else if(inputs.confirmpassword != inputs.password){
            handleError("Password does not match!", "password");
            isValid = false;
        }
        else{
            isValid = true;
        }
        if(isValid){
            redirect();
        }
    };

    // HANDLES
    const handleOnChange = (text, input) => {
        setInputs((prevState) => ({ ...prevState, [input] : text }));
    }

    const handleError = (text, input) => {
        setError((prevState) => ({ ...prevState, [input] : text }));
    }

    const redirect = () =>{
        navigation.navigate("Login");
    }


    return(
        <SafeAreaView style={style.container}>
        {/* HEADER */}
            <View style={style.header}>
                <Text style={style.headerText}>Change{"\n"}Password</Text>
            </View>

        {/* MESSAGE */}
            <View style={style.content}>
                <Text style={style.txtContent}>
                    Your new password must be different from previous used password.
                </Text>
            </View>


            <View style={style.formGroup}>

            {/* PASSWORD */}
                <Input label="New Password" 
                    onChangeText={(text) => handleOnChange(text, "password")}
                    onFocus={() => handleError(null, "password")}
                    password
                    error={error.password}
                    />

            {/* CONFIRM */}
                <Input label="Confirm New Password" 
                    onChangeText={(text) => handleOnChange(text, "confirmpassword")} 
                    password 
                    onFocus={() => handleError(null, "confirmpassword")}
                    error={error.confirmpassword}
                    />
            </View>

            {/* BUTTON */}
            <View style={style.btnGroup}>
                <Button title="Update" onPress={validate}/>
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

    txtContent:{
        fontSize: 14,
        fontFamily: "CeraPro-Light",
        lineHeight: 20,

    },
    headerText:{
        fontFamily: "CeraPro-Regular",
        fontSize: 36,

    },

    formGroup:{
        alignItems: "center",
    },
    btnGroup:{
        alignSelf: "center",
        marginTop: 15,
    },
});

export default ChangePass;