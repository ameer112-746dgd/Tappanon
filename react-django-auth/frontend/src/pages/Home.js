import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../services/api';
import styles from './Home.module.css'; // Import the styles

function Home() {
    const [username, setUsername] = useState('');
    const [loading, setLoading] = useState(true);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchProfile = async () => {
            try {
                const token = localStorage.getItem('access_token');
                if (!token) {
                    throw new Error("No token found");
                }
                // We created this endpoint in the 'account' app tutorial
                const response = await api.get('/account/profile/', {
                    headers: {
                        Authorization: `Bearer ${token}`
                    }
                });
                setUsername(response.data.username);
            } catch (error) {
                console.error("Failed to fetch user profile", error);
                // If token is invalid or expired, log the user out
                navigate('/login');
            } finally {
                setLoading(false);
            }
        };

        fetchProfile();
    }, [navigate]);

    const handleLogout = () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        navigate('/login');
    };

    if (loading) {
        return <div className={styles.loadingText}>Loading...</div>;
    }

    return (
        <div className={styles.homeContainer}>
            <h2 className={styles.title}>Welcome, {username}!</h2>
            <p className={styles.subtitle}>
                You have successfully logged into your dashboard.
            </p>
            <button onClick={handleLogout} className={styles.logoutButton}>
                Logout
            </button>
        </div>
    );
}

export default Home;