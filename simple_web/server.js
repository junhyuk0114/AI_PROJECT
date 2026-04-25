/**
 * npm install express multer axios cors form-data
 */
const express = require('express');
const multer = require('multer');
const axios = require('axios');
const cors = require('cors');
const FormData = require('form-data');
const path = require('path');

const app = express();
const PORT = 3000;
const FASTAPI_URL = 'http://localhost:8000/analyze';

// 미들웨어 설정
app.use(cors());
app.use(express.json());
app.use(express.static('public')); // 정적 파일 서비스

// 메모리 저장소 설정 (FastAPI로 바로 전달하기 위함)
const upload = multer({ storage: multer.memoryStorage() });

// 분석 요청 프록시 API
app.post('/proxy-analyze', upload.single('imageFile'), async (req, res) => {
    try {
        if (!req.file) {
            return res.status(400).json({ success: false, message: '이미지 파일이 없습니다.' });
        }

        // FastAPI로 전달할 FormData 생성
        const formData = new FormData();
        formData.append('imageFile', req.file.buffer, {
            filename: req.file.originalname,
            contentType: req.file.mimetype,
        });
        formData.append('question', req.body.question);

        // FastAPI 서버에 요청 전송
        const response = await axios.post(FASTAPI_URL, formData, {
            headers: {
                ...formData.getHeaders(),
            },
        });

        // 결과 반환
        res.json(response.data);
    } catch (error) {
        console.error('Proxy Error:', error.message);
        res.status(500).json({
            success: false,
            message: '서버 연동 중 오류가 발생했습니다: ' + error.message
        });
    }
});

// 서버 시작
app.listen(PORT, () => {
    console.log(`Web server is running at http://localhost:${PORT}`);
});
