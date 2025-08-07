import React from 'react';
import {
  StyleSheet,
  Text,
  TouchableOpacity,
  Image,
  View,
  ImageBackground,
} from 'react-native';

import { images } from './image';

const ImagePickerAvatar = ({ uri, onPress }) => {
  return (
      <View style={styles.avatar}>
        <Image
          style={styles.avatarImage}  
          source={uri ? { uri } : images.avatar}
        />
        <TouchableOpacity style={styles.addButton} onPress={onPress}>
          <Image style={styles.addButtonIcon} source={images.addButton} />
        </TouchableOpacity>
      </View>
  );
}

const styles = StyleSheet.create({
  imageBackground: {
    flex: 1,
  },
  avatar: {
    alignItems: 'center',
  },
  avatarImage: {
    height: 150,
    width: 150,
    overflow: 'hidden',
    borderColor: '#f3f3f3',
    borderWidth: 2,
    borderRadius: 260 / 2,
  },
  addButton: {
    height: 40,
    width: 40,
    backgroundColor: '#f2f2fC',
    borderRadius: 50,
    position: 'absolute',
    right: 125,
    bottom: 10,
  },
  addButtonIcon: {
    height: 40,
    width: 40,
  },
  usernameText: {
    fontSize: 24,
    fontWeight: '700',
    color: '#ffffff',
    marginTop: 12,
  },
});

export default ImagePickerAvatar;