// IMPORTS
import { SafeAreaView, 
    StyleSheet, 
    View, 
    Image,
    ScrollView,
    Text, 
    StatusBar,
    TouchableOpacity,
    PermissionsAndroid} from 'react-native';
import React, { useState, useCallback } from 'react';


// IMPORT COMPONENTS HERE
import profileimg from "../../../img/profile.jpg";
import Icon from 'react-native-vector-icons/MaterialIcons';

import Input from '../../components/input';
import Input_Short from '../../components/inputshort';
import Button from '../../components/button';
import Loader from '../../components/Loader';

import ImagePickerAvatar from '../../components/ImagePickerAvatar';
import ImageModal from '../../components/ImageModal';

const AddAccount = ({navigation}) => {
    

    const [selectedImage, setSelectedImage] = useState(null);


    const [visible, setVisible] = useState(false);


    const [inputs, setInputs] = React.useState({
        username: '',
        password: '',
        email: '',
        first_name: '',
        last_name: '',
    });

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
        if(!inputs.first_name){
            handleError("First Name is required!", "first_name");
            isValid = false;
        }
        if(!inputs.last_name){
            handleError("Last Name is required!", "last_name");
            isValid = false;
        }
        if(!inputs.email){
            handleError("Email is required!", "email");
            isValid = false;
        }
        else if(!inputs.email.match(/\S+@\S+\.\S+/)){
            handleError("Email Address is invalid!", "email");
            isValid = false;
        }
        else{
            isValid = true;
        }

        if(isValid){
            redirect();
        }
    };  

    // REDIRECT
    const redirect = () =>{

    }

    // HANDLES
    const handleOnChange = (text, input) => {
        setInputs((prevState) => ({ ...prevState, [input] : text }));
    }

    const handleError = (text, input) => {
        setError((prevState) => ({ ...prevState, [input] : text }));
    }
    
    const imageLibrary = () => {

        console.log("Gallery Open");
        
        // ImagePicker.launchImageLibrary(
        //     {
        //         mediaType: "photo",
        //         includeBase64: false,
        //         maxHeight: 200,
        //         maxWidth: 200,
        //     },
        //     (response) => {
        //         setSelectedImage(response);
        //     }
        // );
    };

    const openCamera = async() =>{
        console.log("camera open");
        // try {
        // const granted = await PermissionsAndroid.request(PermissionsAndroid.PERMISSIONS.CAMERA,
        //     {
        //         title: 'App Camera Permission',
        //         message: 'App needs access to your camera ',
        //         buttonNeutral: 'Ask Me Later',
        //         buttonNegative: 'Cancel',
        //         buttonPositive: 'OK',
        //     },
        // );
        // if (granted === PermissionsAndroid.RESULTS.GRANTED) {
        //     ImagePicker.launchCamera(
        //     {
        //         mediaType: 'photo',
        //         includeBase64: false,
        //         maxHeight: 200,
        //         maxWidth: 200,
        //     },
        //     (response) => {
        //         console.log(response);
        //         setSelectedImage(response);
        //     },
        //     );
        // } else {
        //     console.log('Camera permission denied');
        // }
        // } catch (err) {
        // console.warn(err);
        // }
    }

    return(
        <SafeAreaView style={style.container}>
            <ScrollView>

            {/* IMAGE PICKER */}
                <View style={style.avatar_content}>
                    <ImagePickerAvatar uri={selectedImage} onPress={() => setVisible(true)} />
                    <ImageModal
                        isVisible={visible}
                        onClose={() => setVisible(false)}
                        onImageLibraryPress={imageLibrary}
                        onCameraPress={openCamera}
                    />
                </View>

            {/* FORMS */}
                <View style={style.formGroup}>

                    <View style={style.nameGrp}>
                        <Input_Short label="First Name"
                        onChangeText={(text) => handleOnChange(text, "first_name")}
                        onFocus={() => handleError(null, "first_name")}
                        error={error.first_name}
                        />

                        <Input_Short label="Last Name"
                        onChangeText={(text) => handleOnChange(text, "last_name")}
                        onFocus={() => handleError(null, "last_name")}
                        error={error.last_name}
                        />
                    </View>

                    <Input label="Email" 
                    onChangeText={(text) => handleOnChange(text, "email")}
                    onFocus={() => handleError(null, "email")}
                    error={error.email}
                    />

                    <Input label="Username" 
                    onChangeText={(text) => handleOnChange(text, "username")}
                    onFocus={() => handleError(null, "username")}
                    error={error.username}
                    />

                    <Input label="Password" password
                    onChangeText={(text) => handleOnChange(text, "password")}
                    onFocus={() => handleError(null, "password")}
                    error={error.password} 
                    />

                </View>

            {/* BUTTON */}
                <View style={style.btnGroup}>
                    <Button title="Add Account" onPress={validate}/>
                </View>
            </ScrollView>
        </SafeAreaView>
    )
};

const style = StyleSheet.create({
    container:{
        backgroundColor: "white",
        flex: 1,
    },  

    avatar_content:{
        marginTop: 20,
    },  

    formGroup:{
        marginTop: 20,
        alignItems: "center",
    },

    nameGrp:{
        flexDirection: "row",
        justifyContent: "center",
    },

    btnGroup:{
        marginTop: 20,
        alignItems: "center",
    }
});

export default AddAccount;