import React, { useState } from 'react';

const Register = () => {
    const [userName, setUserName] = useState('');
    const [firstName, setFirstName] = useState('');
    const [lastName, setLastName] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [message, setMessage] = useState('');

    const register = async (event) => {
        event.preventDefault();

        try {
            const response = await fetch('/djangoapp/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    userName,
                    firstName,
                    lastName,
                    email,
                    password
                })
            });

            const data = await response.json();

            if (response.ok && data.status === 'Registered') {
                setMessage('Registration successful!');
            } else {
                setMessage(data.message || 'Registration failed.');
            }
        } catch (error) {
            setMessage('Unable to register.');
        }
    };

    return (
        <div className="container mt-5">
            <h2>Sign-up</h2>

            <form onSubmit={register}>

                <label>Username</label>
                <input type="text" className="form-control"
                    value={userName}
                    onChange={e => setUserName(e.target.value)}
                    required />

                <label>First Name</label>
                <input type="text" className="form-control"
                    value={firstName}
                    onChange={e => setFirstName(e.target.value)}
                    required />

                <label>Last Name</label>
                <input type="text" className="form-control"
                    value={lastName}
                    onChange={e => setLastName(e.target.value)}
                    required />

                <label>Email</label>
                <input type="email" className="form-control"
                    value={email}
                    onChange={e => setEmail(e.target.value)}
                    required />

                <label>Password</label>
                <input type="password" className="form-control"
                    value={password}
                    onChange={e => setPassword(e.target.value)}
                    required />

                <button type="submit"
                    className="btn btn-primary mt-3">
                    Register
                </button>

                <p>{message}</p>

            </form>
        </div>
    );
};

export default Register;
